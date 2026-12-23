#!/usr/bin/python3
"""Full-screen photo slideshow with transitions, a clock and the date taken.

Experimental version that draws on the graphics chip (OpenGL ES, Wayland).
Pictures are turned for the panel when loaded, so the desktop can pass them on
without turning them again. Exit codes: 10 closed by hand, 11 planned restart,
12 no photo to show.
"""
import ctypes as C
import os
import random
import subprocess
import sys
import threading
import time

import cairo
import gi
from PIL import Image, ImageOps

gi.require_version("Gdk", "3.0")
gi.require_version("PangoCairo", "1.0")
from gi.repository import Gdk, GLib, Pango, PangoCairo

import gltransitions
import deskclock
from departures import Departures
from weather import Weather

KINDS = (".jpg", ".jpeg", ".png", ".webp")
KNOWN = ("fade", "crossfade", "slide", "zoom")
RESCAN = 30     # seconds between looks for new and deleted photos
ZOOM = 1.12     # how far the slow zoom goes
MARGIN = 28     # distance of the texts from the screen edge


def number(name, default, lowest):
    try:
        return max(lowest, float(os.environ.get(name, default)))
    except ValueError:
        return default


def wanted(name, default):
    return os.environ.get(name, default).lower() in ("yes", "1", "true", "on")


PHOTO_DIR = os.environ.get("PHOTO_DIR", "/srv/photos")
INTERVAL = number("INTERVAL", 20, 2)
TRANSITION = min(number("TRANSITION", 1, 0.1), INTERVAL / 2)
REOPEN = number("REOPEN_HOURS", 12, 0.001) * 3600


def chosen(names):
    """The wanted effects: own ones, single GL Transitions, or gl for all of those."""
    effects, others = [], gltransitions.available()
    for name in names:
        if name == "gl":
            effects += sorted(others)
        elif name in KNOWN or name in others:
            effects.append(name)
    return effects


EFFECTS = chosen(os.environ.get("EFFECTS", "").split())
STATS = "PHOTO_STATS" in os.environ     # print how smooth each effect was


class Deck:
    """All photos in random order, kept in step with the folder."""

    def __init__(self):
        self.known, self.queue, self.last, self.scanned = set(), [], None, None

    def rescan(self):
        if self.scanned and time.monotonic() - self.scanned < RESCAN:
            return
        self.scanned = time.monotonic()
        found = {os.path.join(folder, name) for folder, _, names in os.walk(PHOTO_DIR)
                 for name in names if name.lower().endswith(KINDS) and name[0] != "."}
        self.queue = [p for p in self.queue if p in found]
        if self.known:
            for path in found - self.known:
                self.queue.insert(random.randint(0, len(self.queue)), path)
        self.known = found

    def next(self):
        self.rescan()
        if not self.queue:
            self.queue = random.sample(sorted(self.known), len(self.known))
            if len(self.queue) > 1 and self.queue[0] == self.last:
                self.queue.append(self.queue.pop(0))
        self.last = self.queue.pop(0) if self.queue else None
        return self.last


class Photo:
    """One photo, already scaled to the screen."""

    def __init__(self, path, effect, width, height):
        self.path, self.effect, self.shown = path, effect, None
        self.zoom = effect == "zoom"
        self.inward = random.random() < 0.5
        self.focus = random.uniform(0.2, 0.8), random.uniform(0.2, 0.8)
        if self.zoom:
            width, height = round(width * ZOOM), round(height * ZOOM)
        with Image.open(path) as image:
            exif = image.getexif()
            self.taken = date_taken(exif)
            box = (height, width) if exif.get(0x0112, 1) >= 5 else (width, height)
            image.draft("RGB", box)     # JPG: decode only as large as needed
            ratio = min(box[0] / image.width, box[1] / image.height)
            size = [max(1, round(side * ratio)) for side in image.size]
            image = image.convert("RGBA" if image.has_transparency_data else "RGB")
            image = image.resize(size, Image.Resampling.BICUBIC, reducing_gap=2)
            image.getexif()[0x0112] = exif.get(0x0112, 1)
            image = ImageOps.exif_transpose(image).convert("RGBA")
        canvas = Image.new("RGBA", (width, height), "black")
        canvas.alpha_composite(image, ((width - image.width) // 2, (height - image.height) // 2))
        self.picture = turned(canvas)
        self.label = text([(f"Taken {self.taken}", 20)]) if self.taken else None

    def part(self, now):
        """The part of the picture to show (x, y, width, height), from 0 to 1."""
        if not self.zoom:
            return 0, 0, 1, 1
        done = min(1, (now - (self.shown or now)) / (INTERVAL + TRANSITION))
        size = 1 / (1 + (ZOOM - 1) * (done if self.inward else 1 - done))
        return (1 - size) * self.focus[0], (1 - size) * self.focus[1], size, size


def date_taken(exif):
    details = exif.get_ifd(0x8769)
    for tag in (0x9003, 0x9004):        # taken, digitised
        try:
            day = time.strptime(str(details.get(tag, ""))[:10], "%Y:%m:%d")
            return f"{day.tm_mday} {time.strftime('%B %Y', day)}"
        except ValueError:
            pass
    return None


def text(lines, right=False):
    """White text with a dark outline, readable on any photo."""
    scratch = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 1, 1))

    def layout_on(cr):
        layout = PangoCairo.create_layout(cr)
        layout.set_markup("\n".join(f'<span font="Sans Bold {size}">{GLib.markup_escape_text(line)}</span>'
                                    for line, size in lines))
        layout.set_alignment(Pango.Alignment.RIGHT if right else Pango.Alignment.LEFT)
        return layout

    width, height = layout_on(scratch).get_pixel_size()
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, width + 8, height + 8)
    cr = cairo.Context(surface)
    cr.move_to(4, 4)
    PangoCairo.layout_path(cr, layout_on(cr))
    cr.set_source_rgba(0, 0, 0, 0.6)
    cr.set_line_width(5)
    cr.set_line_join(cairo.LINE_JOIN_ROUND)
    cr.stroke_preserve()
    cr.set_source_rgb(1, 1, 1)
    cr.fill()
    return from_cairo(surface)


def from_cairo(surface):
    surface.flush()
    return turned(Image.frombytes("RGBA", (surface.get_width(), surface.get_height()),
                                  bytes(surface.get_data()), "raw", "BGRA", surface.get_stride()))


def screen_turn():
    """How far the desktop turns the screen, in quarters."""
    try:
        out = subprocess.run(["wlr-randr"], capture_output=True, text=True, timeout=5).stdout
        return {"90": 1, "180": 2, "270": 3}.get(out.split("Transform:")[1].split()[0], 0)
    except (OSError, IndexError, subprocess.SubprocessError):
        return 0


TURN = screen_turn()


class Picture:
    """Pixels already turned for the panel; size is as seen by the viewer."""

    def __init__(self, image):
        self.size, self.texture = image.size, None
        if TURN:
            image = image.transpose((Image.Transpose.ROTATE_90, Image.Transpose.ROTATE_180,
                                     Image.Transpose.ROTATE_270)[TURN - 1])
        self.stored, self.pixels = image.size, image.tobytes()


def turned(image):
    return Picture(image)


def empty(stored):
    """A picture for the chip to draw into."""
    picture = Picture.__new__(Picture)
    picture.size = picture.stored = stored
    picture.texture = picture.pixels = None
    return picture


def turn(x, y, width, height, full_width, full_height):
    """The same rectangle, on the turned panel."""
    if TURN == 1:
        return y, full_width - x - width, height, width
    if TURN == 2:
        return full_width - x - width, full_height - y - height, width, height
    if TURN == 3:
        return full_height - y - height, x, height, width
    return x, y, width, height


P, I, U, F = C.c_void_p, C.c_int, C.c_uint, C.c_float
FRAME_DONE = C.CFUNCTYPE(None, P, P, C.c_uint32)
VERTEX = b"""attribute vec2 p; uniform vec4 place, from_a, from_b; varying vec2 a, b;
void main() { a = from_a.xy + p * from_a.zw; b = from_b.xy + p * from_b.zw;
  vec2 at = place.xy + p * place.zw; gl_Position = vec4(at.x * 2.0 - 1.0, 1.0 - at.y * 2.0, 0.0, 1.0); }"""
ONE = b"""precision highp float; varying vec2 a; uniform sampler2D first; uniform float light;
void main() { gl_FragColor = texture2D(first, a) * light; }"""
BOTH = b"""precision highp float; varying vec2 a, b; uniform sampler2D first, second; uniform float light;
void main() { gl_FragColor = mix(texture2D(first, a), texture2D(second, b), light); }"""
# Reduces a picture by reading every pixel of it, without needing more of the chip's memory
REDUCE = """precision highp float; varying vec2 a; uniform sampler2D first; const int n = %d;
void main() { vec4 sum = vec4(0.0);
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++)
    sum += texture2D(first, a + ((vec2(float(i), float(j)) + 0.5) / float(n) - 0.5) / vec2(%d.0, %d.0));
  gl_FragColor = sum / float(n * n); }"""


def pointer(thing):
    get = C.pythonapi.PyCapsule_GetPointer
    get.restype, get.argtypes = P, [C.py_object, C.c_char_p]
    return get(thing.__gpointer__, None)


class Chip:
    """Draws on a window with OpenGL ES."""

    def __init__(self, display, window, size, ready):
        self.size, self.ready = size, ready
        gdk, self.way = C.CDLL("libgdk-3.so.0"), C.CDLL("libwayland-client.so.0")
        way_egl, self.egl, self.gl = (C.CDLL(name) for name in
                                      ("libwayland-egl.so.1", "libEGL.so.1", "libGLESv2.so.2"))
        egl, gl, way = self.egl, self.gl, self.way
        for function in (gdk.gdk_wayland_window_get_wl_surface, gdk.gdk_wayland_display_get_wl_display):
            function.restype, function.argtypes = P, [P]
        way.wl_proxy_marshal_constructor.restype = P
        way.wl_proxy_marshal_constructor.argtypes = [P, C.c_uint32, P, P]
        way.wl_proxy_marshal.argtypes = [P, C.c_uint32, I]
        way.wl_proxy_add_listener.argtypes = [P, P, P]
        way.wl_proxy_destroy.argtypes = [P]
        self.callback = C.addressof(C.c_byte.in_dll(way, "wl_callback_interface"))
        way_egl.wl_egl_window_create.restype, way_egl.wl_egl_window_create.argtypes = P, [P, I, I]
        egl.eglGetPlatformDisplay.restype, egl.eglGetPlatformDisplay.argtypes = P, [U, P, P]
        egl.eglInitialize.argtypes = [P, P, P]
        egl.eglChooseConfig.argtypes = [P, P, P, I, P]
        egl.eglGetConfigAttrib.argtypes = [P, P, I, P]
        egl.eglCreateContext.restype, egl.eglCreateContext.argtypes = P, [P, P, P, P]
        egl.eglCreateWindowSurface.restype, egl.eglCreateWindowSurface.argtypes = P, [P, P, P, P]
        egl.eglMakeCurrent.argtypes = [P, P, P, P]
        egl.eglSwapBuffers.argtypes, egl.eglSwapInterval.argtypes = [P, P], [P, I]
        gl.glGetString.restype = C.c_char_p
        gl.glUniform1f.argtypes, gl.glUniform4f.argtypes = [I, F], [I, F, F, F, F]
        gl.glVertexAttribPointer.argtypes = [U, I, U, C.c_ubyte, I, P]
        gl.glTexImage2D.argtypes = [U, I, I, I, I, I, U, U, P]
        gl.glClearColor.argtypes = [F] * 4

        self.surface = gdk.gdk_wayland_window_get_wl_surface(pointer(window))
        self.display = egl.eglGetPlatformDisplay(
            0x31D8, gdk.gdk_wayland_display_get_wl_display(pointer(display)), None)
        self.need(self.display and egl.eglInitialize(self.display, None, None), "EGL")
        egl.eglBindAPI(0x30A0)
        configs, count = (P * 64)(), I()
        # Window, OpenGL ES 2, 8 bits per colour, no transparency
        egl.eglChooseConfig(self.display, (I * 11)(0x3033, 4, 0x3040, 4, 0x3024, 8, 0x3021, 0, 0x3025, 0, 0x3038),
                            configs, 64, C.byref(count))
        plain = [c for c in configs[:count.value] if self.attribute(c, 0x3024) == 8
                 and self.attribute(c, 0x3021) == 0] or configs[:count.value]
        self.need(plain, "screen format")
        context = egl.eglCreateContext(self.display, plain[0], None, (I * 3)(0x3098, 2, 0x3038))
        panel = size if TURN in (0, 2) else size[::-1]
        way.wl_proxy_marshal(self.surface, 7, TURN)     # wl_surface.set_buffer_transform
        self.target = egl.eglCreateWindowSurface(
            self.display, plain[0], way_egl.wl_egl_window_create(self.surface, *panel), None)
        self.need(context and self.target
                  and egl.eglMakeCurrent(self.display, self.target, self.target, context), "drawing")
        egl.eglSwapInterval(self.display, 0)            # paced by the desktop instead, see request
        self.name = gl.glGetString(0x1F01).decode()
        self.panel, self.into = panel, U()
        gl.glGenFramebuffers(1, C.byref(self.into))
        gl.glViewport(0, 0, *panel)
        self.corners = (F * 8)(0, 0, 1, 0, 0, 1, 1, 1)
        gl.glEnableVertexAttribArray(0)
        gl.glVertexAttribPointer(0, 2, 0x1406, 0, 0, self.corners)
        gl.glBlendFunc(1, 0x0303)
        gl.glClearColor(0, 0, 0, 1)
        self.one, self.both, self.reducers = self.program(ONE), self.program(BOTH), {}
        self.thunk = FRAME_DONE(self.frame_done)
        self.listener = (P * 1)(C.cast(self.thunk, P).value)

    @staticmethod
    def need(works, what):
        if not works:
            raise RuntimeError(f"graphics chip: {what} not available")

    def attribute(self, config, which):
        value = I()
        self.egl.eglGetConfigAttrib(self.display, config, which, C.byref(value))
        return value.value

    def program(self, fragment, vertex=VERTEX, first="first", second="second",
                others=("place", "from_a", "from_b", "light")):
        gl, program, good = self.gl, self.gl.glCreateProgram(), I()
        for kind, source in ((0x8B31, vertex), (0x8B30, fragment)):
            shader = gl.glCreateShader(kind)
            gl.glShaderSource(shader, 1, (C.c_char_p * 1)(source), None)
            gl.glCompileShader(shader)
            gl.glAttachShader(program, shader)
            gl.glDeleteShader(shader)       # goes together with the program
        gl.glBindAttribLocation(program, 0, b"p")
        gl.glLinkProgram(program)
        gl.glGetProgramiv(program, 0x8B82, C.byref(good))
        self.need(good.value, "shader")
        gl.glUseProgram(program)
        where = {name: gl.glGetUniformLocation(program, name.encode())
                 for name in (first, second, *others)}
        gl.glUniform1i(where[first], 0)
        gl.glUniform1i(where[second], 1)
        return program, where

    def prepare(self, name, first, second):
        """Gets a GL Transitions effect ready, so that it can start without a pause."""
        less = gltransitions.SMALLER.get(name, 1)
        effect = self.program(gltransitions.source(name, TURN, self.size[0] / self.size[1]),
                              gltransitions.VERTEX % (b"-1.0" if less == 1 else b"1.0"),
                              "my_first", "my_second", ("my_part_a", "my_part_b", "progress"))
        small = []
        if less > 1:
            size = [side // less for side in self.panel]
            small = [self.reduced(first, size, less), self.reduced(second, size, less), empty(size)]
        effect += (small,)
        # The first use completes the preparation; the next picture starts by clearing this
        self.draw_transition(effect, first, (0, 0, 1, 1), second, (0, 0, 1, 1), 0)
        self.gl.glFlush()
        return effect

    def drop(self, effect):
        self.gl.glDeleteProgram(effect[0])
        for picture in effect[2]:
            self.free(picture)

    def draw_into(self, picture):
        """Sends all drawing into a picture, or back to the screen with None."""
        gl = self.gl
        if picture:
            self.bind(0, picture)
            gl.glBindFramebuffer(0x8D40, self.into)
            gl.glFramebufferTexture2D(0x8D40, 0x8CE0, 0x0DE1, picture.texture, 0)
        else:
            gl.glBindFramebuffer(0x8D40, 0)
        gl.glViewport(0, 0, *(picture.stored if picture else self.panel))

    def reduced(self, picture, size, less):
        """A small copy of a picture, without the flicker of skipped pixels."""
        gl, small = self.gl, empty(size)
        if less not in self.reducers:       # each reading already averages 2 x 2 pixels
            self.reducers[less] = self.program((REDUCE % ((less + 1) // 2, *size)).encode())
        self.draw_into(small)
        program, where = self.reducers[less]
        gl.glUseProgram(program)
        self.bind(0, picture)
        gl.glUniform4f(where["place"], 0, 0, 1, 1)
        gl.glUniform4f(where["from_a"], 0, 1, 1, -1)    # pictures are stored from the top
        gl.glDisable(0x0BE2)
        gl.glDrawArrays(5, 0, 4)
        self.draw_into(None)
        return small

    def draw_transition(self, effect, first, first_part, second, second_part, done):
        gl, (program, where, small) = self.gl, effect
        if small:
            self.draw_into(small[2])
        gl.glUseProgram(program)
        self.bind(0, small[0] if small else first)
        self.bind(1, small[1] if small else second)
        gl.glUniform4f(where["my_part_a"], *turn(*first_part, 1, 1))
        gl.glUniform4f(where["my_part_b"], *turn(*second_part, 1, 1))
        gl.glUniform1f(where["progress"], done)
        gl.glDisable(0x0BE2)
        gl.glDrawArrays(5, 0, 4)
        if small:
            self.draw_into(None)
            self.draw(small[2])
            # The sharp photo gives way at the start and comes back at the end
            if done < 0.1:
                self.draw(first, first_part, light=1 - done / 0.1, blend=True, fill=True)
            elif done > 0.85:
                self.draw(second, second_part, light=(done - 0.85) / 0.15, blend=True, fill=True)

    def bind(self, unit, picture):
        gl = self.gl
        gl.glActiveTexture(0x84C0 + unit)
        if picture.texture is None:
            picture.texture = U()
            gl.glGenTextures(1, C.byref(picture.texture))
            gl.glBindTexture(0x0DE1, picture.texture)
            for name, value in ((0x2801, 0x2601), (0x2800, 0x2601), (0x2802, 0x812F), (0x2803, 0x812F)):
                gl.glTexParameteri(0x0DE1, name, value)
            gl.glTexImage2D(0x0DE1, 0, 0x1908, *picture.stored, 0, 0x1908, 0x1401, picture.pixels)
            picture.pixels = None
        else:
            gl.glBindTexture(0x0DE1, picture.texture)

    def free(self, picture):
        if picture and picture.texture is not None:
            self.gl.glDeleteTextures(1, C.byref(picture.texture))
            picture.texture = None

    def draw(self, picture, part=(0, 0, 1, 1), x=0, y=0, light=1, second=None, second_part=None, blend=False,
             fill=False):
        """Puts a picture on the screen; with a second one, light is the mix of the two."""
        gl = self.gl
        program, where = self.both if second else self.one
        gl.glUseProgram(program)
        self.bind(0, picture)
        if second:
            self.bind(1, second)
            gl.glUniform4f(where["from_b"], *turn(*second_part, 1, 1))
        width, height = self.size if fill or not blend else picture.size
        gl.glUniform4f(where["place"], *turn(x / self.size[0], y / self.size[1],
                                             width / self.size[0], height / self.size[1], 1, 1))
        gl.glUniform4f(where["from_a"], *turn(*part, 1, 1))
        gl.glUniform1f(where["light"], light)
        (gl.glEnable if blend else gl.glDisable)(0x0BE2)
        gl.glDrawArrays(5, 0, 4)

    def request(self):
        """Has self.ready called once, when the desktop wants the next picture."""
        callback = self.way.wl_proxy_marshal_constructor(self.surface, 3, self.callback, None)
        self.way.wl_proxy_add_listener(callback, self.listener, None)

    def frame_done(self, _, callback, __):
        self.way.wl_proxy_destroy(callback)
        self.ready()

    def show(self):
        self.egl.eglSwapBuffers(self.display, self.target)
        problem = self.gl.glGetError()
        if problem:
            print(f"photo-slideshow: graphics error {problem:#x}", file=sys.stderr, flush=True)


class Slideshow:
    def __init__(self):
        Gdk.init([])
        self.display = Gdk.Display.get_default()
        area = (self.display.get_primary_monitor() or self.display.get_monitor(0)).get_geometry()
        self.size = area.width, area.height
        self.deck, self.turn, self.code, self.skipped = Deck(), 0, 0, set()
        self.photo = self.coming = self.started = self.name = self.window = self.chip = None
        self.effect = None      # the GL Transitions effect in use
        self.due, self.waiting, self.again, self.frames = 0, 0, False, []
        self.clock, self.clock_text = None, ""
        self.loop = GLib.MainLoop()
        GLib.timeout_add_seconds(max(1, round(REOPEN)), self.leave, 11)
        self.desk_clock = os.environ.get("CLOCK") == "desktop"
        if self.desk_clock or wanted("CLOCK", "yes"):
            self.update_clock()
            GLib.timeout_add_seconds(1, self.update_clock)
        GLib.timeout_add_seconds(1, self.unstick)
        self.weather, self.forecast = Weather(os.environ.get("WEATHER_PLACE", "")), None
        GLib.timeout_add_seconds(2, self.update_weather)
        self.departures, self.board = Departures(), None
        if self.departures.on:
            GLib.timeout_add_seconds(2, self.update_departures)
        self.load()

    def leave(self, code):
        self.code = code
        self.loop.quit()
        return True

    def open(self):
        looks = Gdk.WindowAttr()
        looks.title, looks.window_type, looks.wclass = "Photo slideshow", Gdk.WindowType.TOPLEVEL, 0
        looks.width, looks.height = self.size
        looks.event_mask = (Gdk.EventMask.KEY_PRESS_MASK | Gdk.EventMask.BUTTON_PRESS_MASK
                            | Gdk.EventMask.STRUCTURE_MASK)
        self.window = Gdk.Window.new(None, looks, Gdk.WindowAttributesType.TITLE)
        self.window.set_title("Photo slideshow")
        self.window.set_cursor(Gdk.Cursor.new_for_display(self.display, Gdk.CursorType.BLANK_CURSOR))
        Gdk.event_handler_set(self.on_event)
        self.window.fullscreen()
        self.window.show()

    def on_event(self, event, *_):
        kind = event.type
        if kind == Gdk.EventType.CONFIGURE and not self.chip:
            # The desktop has accepted the window, so it may be drawn on from now
            self.chip = Chip(self.display, self.window, self.size, self.next_frame)
            if STATS:
                print("renderer:", self.chip.name, "turn", TURN, flush=True)
            self.draw()
        elif kind == Gdk.EventType.KEY_PRESS and event.keyval in (Gdk.KEY_Escape, Gdk.KEY_q, Gdk.KEY_Q):
            self.leave(10)
        elif kind == Gdk.EventType.DELETE or (kind == Gdk.EventType.DOUBLE_BUTTON_PRESS and event.button == 1):
            self.leave(10)

    # Loading, in the background so that nothing on screen waits for it

    def load(self):
        threading.Thread(target=self.load_next, daemon=True).start()
        return False

    def load_next(self):
        effect = EFFECTS[self.turn % len(EFFECTS)] if EFFECTS else None
        photo, begun = None, time.monotonic()
        try:
            self.deck.rescan()
            for _ in range(len(self.deck.known)):
                path = self.deck.next()
                if not path:
                    break
                try:
                    photo = Photo(path, effect, *self.size)
                    break
                except Exception as problem:
                    if path in self.skipped:
                        continue        # mentioned before
                    self.skipped.add(path)
                    print(f"photo-slideshow: skipped {path}: {problem}", file=sys.stderr)
        finally:
            if STATS and photo:
                print(f"load {time.monotonic() - begun:.2f}s {os.path.basename(photo.path)}", flush=True)
            GLib.idle_add(self.loaded, photo)

    def loaded(self, photo):
        if photo and not self.photo:
            self.photo, photo.shown = photo, time.monotonic()
            self.due = photo.shown + INTERVAL
            self.open()
            self.load()
        elif photo:
            self.coming = photo
            if self.chip and photo.effect and photo.effect not in KNOWN:
                try:
                    self.effect = self.chip.prepare(photo.effect, self.photo.picture, photo.picture)
                except (RuntimeError, ValueError, OSError) as problem:
                    print(f"photo-slideshow: {photo.effect}: {problem}", file=sys.stderr, flush=True)
                    photo.effect = "crossfade"
            wait = max(0, self.due - time.monotonic())
            GLib.timeout_add(round(wait * 1000), self.switch)
        elif not self.photo:
            self.leave(12)
        else:
            GLib.timeout_add_seconds(5, self.load)
        return False

    # Showing

    def switch(self):
        now = time.monotonic()
        self.due = now + INTERVAL
        if self.coming.path == self.photo.path or not os.path.exists(self.coming.path):
            self.coming = None      # the only photo, or deleted in the meantime
            self.drop_effect()
            GLib.timeout_add(1000, self.load)
            return False
        self.turn += 1
        self.coming.shown = now
        if self.coming.effect:
            self.started, self.frames = now, []
            if wanted("EFFECT_NAME", "no"):
                self.free(self.name)
                self.name = text([(self.coming.effect, 20)])
            # Also ends when the desktop asks for no pictures, as behind another window
            GLib.timeout_add(round(TRANSITION * 1000) + 500, self.overdue, self.coming)
            self.draw()
        else:
            self.finish()
            self.draw()
        return False

    def finish(self):
        if STATS and len(self.frames) > 1:
            gaps = [b - a for a, b in zip(self.frames, self.frames[1:])]
            print(f"{self.coming.effect}: {len(gaps) / sum(gaps):.1f} pictures/s, "
                  f"longest gap {max(gaps) * 1000:.0f} ms", flush=True)
        old = self.photo
        self.photo, self.coming, self.started, self.frames = self.coming, None, None, []
        self.free(old.picture)
        self.free(old.label)
        self.drop_effect()
        self.load()

    def drop_effect(self):
        if self.effect:
            self.chip.drop(self.effect)
            self.effect = None

    def free(self, picture):
        if self.chip:
            self.chip.free(picture)

    def overdue(self, photo):
        if self.started and self.coming is photo:
            self.finish()
            self.draw()
        return False

    def update_clock(self):
        now = time.localtime()
        # Until the tablet has fetched the time from the network it is wrong
        shown = time.strftime("%H:%M", now) if now.tm_year >= 2026 else ""
        if shown != self.clock_text:
            self.clock_text = shown
            day = f"{time.strftime('%A', now)} {now.tm_mday} {time.strftime('%B', now)}"
            self.free(self.clock)
            if shown and self.desk_clock:
                self.clock = from_cairo(deskclock.picture(now))
            else:
                self.clock = text([(shown, 44), (day, 20)], right=True) if shown else None
            self.draw()
        return True

    def update_weather(self):
        if self.weather.changed():
            self.free(self.forecast)
            self.forecast = from_cairo(self.weather.picture) if self.weather.picture else None
            self.draw()
        return bool(self.weather.place)

    def update_departures(self):
        if self.departures.changed():
            self.free(self.board)
            self.board = from_cairo(self.departures.picture) if self.departures.picture else None
            self.draw()
        return True

    def unstick(self):
        """The desktop's request can get lost, for example while windows change."""
        if self.waiting and (self.again or self.started or self.photo.zoom):
            self.draw()
        return True

    def next_frame(self):
        self.waiting = 0
        if self.started or self.photo.zoom or self.again:
            self.draw()

    def draw(self):
        if not self.chip or time.monotonic() - self.waiting < 1:
            self.again = True       # drawn when the desktop asks for the next picture
            return
        if self.waiting and STATS:
            print("the desktop did not ask for a picture, going on", flush=True)
        self.again = False
        self.chip.gl.glClear(0x4000)    # nothing of the last picture has to be kept
        now, done = time.monotonic(), 1
        if self.started and now - self.started >= TRANSITION:
            self.finish()
        if self.started:
            self.frames.append(now)
            done = (now - self.started) / TRANSITION
            if not self.effect:     # the others bring their own pace
                done = done * done * (3 - 2 * done)     # gentle start and end
            self.draw_effect(now, done)
        else:
            self.chip.draw(self.photo.picture, self.photo.part(now))
        if wanted("PHOTO_DATE", "yes"):
            if self.started:
                self.draw_text(self.photo.label, "left", 1 - 2 * done)
                self.draw_text(self.coming.label, "left", 2 * done - 1)
            else:
                self.draw_text(self.photo.label, "left")
        self.draw_text(self.forecast, "corner")
        self.draw_text(self.board, "board")
        self.draw_text(self.clock, "middle" if self.desk_clock else "right")
        self.draw_text(self.name, "top")
        self.waiting = time.monotonic()
        self.chip.request()
        self.chip.show()

    def draw_effect(self, now, done):
        old, new, chip = self.photo, self.coming, self.chip
        if self.effect:
            chip.draw_transition(self.effect, old.picture, old.part(now), new.picture, new.part(now), done)
        elif new.effect == "fade":
            shown = old if done < 0.5 else new
            chip.draw(shown.picture, shown.part(now), light=abs(1 - 2 * done))
        elif new.effect == "slide":
            edge = round(self.size[0] * done)
            chip.draw(old.picture, old.part(now), x=-edge)
            chip.draw(new.picture, new.part(now), x=self.size[0] - edge)
        else:       # crossfade; a zooming photo comes in the same way
            chip.draw(old.picture, old.part(now), light=done, second=new.picture, second_part=new.part(now))

    def draw_text(self, picture, place, alpha=1):
        if not picture or alpha <= 0:
            return
        margin = MARGIN // 2 if place in ("corner", "board") else MARGIN
        x = self.size[0] - margin - picture.size[0] if place in ("right", "board") else margin
        if place == "middle":
            x = (self.size[0] - picture.size[0]) // 2
        y = margin if place in ("top", "middle") else self.size[1] - margin - picture.size[1]
        if place == "left" and self.forecast:
            y -= self.forecast.size[1]
        if place == "board" and self.clock and not self.desk_clock:
            y -= self.clock.size[1] + MARGIN // 2
        self.chip.draw(picture, x=x, y=y, light=alpha, blend=True)


show = Slideshow()
show.loop.run()
sys.stdout.flush()
os._exit(show.code)
