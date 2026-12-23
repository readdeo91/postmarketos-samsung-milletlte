#!/usr/bin/python3
"""Tries the GL Transitions effects in memory, nothing on screen: does it work, how fast?

Usage: measure-effects.py DEVICE RESULTS [NAME...]
NAME/2 draws at half the width and height, with photos reduced as much, NAME/3 at a third.
Run it again to continue; effects that are already in RESULTS are skipped. Each line has
the name, ok or the problem, pictures per second at the slowest moment, the seconds it
took to prepare, and pictures per second over the whole effect. An effect slower than 2.5
pictures per second is not measured further, because the chip gives up on very long
drawings. DEVICE is for example /dev/dri/renderD128.
"""
import ctypes as C
import os
import subprocess
import sys
import time

from PIL import Image, ImageChops, ImageStat

import gltransitions

WIDTH, HEIGHT, TURN = 1280, 800, 3      # as seen by the viewer; the panel is upright
MOMENTS = (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1)
P, I, U, F = C.c_void_p, C.c_int, C.c_uint, C.c_float


def pictures():
    """Two pictures with enough detail and different colours."""
    for picture in range(2):
        wide = Image.linear_gradient("L").resize((WIDTH, HEIGHT))
        round_ = Image.radial_gradient("L").resize((WIDTH, HEIGHT))
        rough = Image.effect_noise((WIDTH, HEIGHT), 60)
        bands = (wide, round_, rough) if picture else (rough, wide.transpose(0), ImageChops.invert(round_))
        yield Image.merge("RGB", bands).convert("RGBA")


def start(device):
    gbm, egl, gl = (C.CDLL(n) for n in ("libgbm.so.1", "libEGL.so.1", "libGLESv2.so.2"))
    gbm.gbm_create_device.restype = P
    egl.eglGetPlatformDisplay.restype = egl.eglCreateContext.restype = P
    egl.eglGetPlatformDisplay.argtypes = [U, P, P]
    egl.eglInitialize.argtypes, egl.eglChooseConfig.argtypes = [P, P, P], [P, P, P, I, P]
    egl.eglCreateContext.argtypes, egl.eglMakeCurrent.argtypes = [P, P, P, P], [P] * 4
    gl.glGetString.restype = C.c_char_p
    gl.glUniform1f.argtypes, gl.glUniform4f.argtypes = [I, F], [I, F, F, F, F]
    gl.glVertexAttribPointer.argtypes = [U, I, U, C.c_ubyte, I, P]
    gl.glTexImage2D.argtypes = [U, I, I, I, I, I, U, U, P]
    gl.glReadPixels.argtypes = [I, I, I, I, U, U, P]
    display = egl.eglGetPlatformDisplay(0x31D7, gbm.gbm_create_device(os.open(device, os.O_RDWR)), None)
    config, count = P(), I()
    if not (display and egl.eglInitialize(display, None, None)):
        sys.exit("EGL did not start")
    egl.eglBindAPI(0x30A0)
    egl.eglChooseConfig(display, (I * 5)(0x3033, 0, 0x3040, 4, 0x3038), C.byref(config), 1, C.byref(count))
    context = egl.eglCreateContext(display, config, None, (I * 3)(0x3098, 2, 0x3038))
    if not egl.eglMakeCurrent(display, None, None, context):
        sys.exit("no drawing context")
    name = gl.glGetString(0x1F01).decode()
    if "llvmpipe" in name or "softpipe" in name:
        sys.exit("NOT the graphics chip: the processor is drawing")
    return gl


def texture(gl, width, height, data):
    number = U()
    gl.glGenTextures(1, C.byref(number))
    gl.glBindTexture(0xDE1, number)
    for key, value in ((0x2801, 0x2601), (0x2800, 0x2601), (0x2802, 0x812F), (0x2803, 0x812F)):
        gl.glTexParameteri(0xDE1, key, value)
    gl.glTexImage2D(0xDE1, 0, 0x1908, width, height, 0, 0x1908, 0x1401, data)
    return number


def program(gl, fragment):
    result, good, log = gl.glCreateProgram(), I(), C.create_string_buffer(300)
    for kind, code in ((0x8B31, gltransitions.VERTEX % b"1.0"), (0x8B30, fragment)):
        shader = gl.glCreateShader(kind)
        gl.glShaderSource(shader, 1, (C.c_char_p * 1)(code), None)
        gl.glCompileShader(shader)
        gl.glGetShaderiv(shader, 0x8B81, C.byref(good))
        if not good.value:
            gl.glGetShaderInfoLog(shader, 300, None, log)
            raise ValueError("refused: " + log.value.decode(errors="replace"))
        gl.glAttachShader(result, shader)
        gl.glDeleteShader(shader)
    gl.glBindAttribLocation(result, 0, b"p")
    gl.glLinkProgram(result)
    gl.glGetProgramiv(result, 0x8B82, C.byref(good))
    if not good.value:
        gl.glGetProgramInfoLog(result, 300, None, log)
        raise ValueError("refused: " + log.value.decode(errors="replace"))
    return result


def worker(device, names):
    gl = start(device)
    panel = HEIGHT, WIDTH
    turned = [image.transpose(Image.Transpose.ROTATE_270) for image in pictures()]
    target = texture(gl, *panel, None)
    into = U()
    gl.glGenFramebuffers(1, C.byref(into))
    gl.glBindFramebuffer(0x8D40, into)
    gl.glFramebufferTexture2D(0x8D40, 0x8CE0, 0xDE1, target, 0)
    corners = (F * 8)(0, 0, 1, 0, 0, 1, 1, 1)
    gl.glEnableVertexAttribArray(0)
    gl.glVertexAttribPointer(0, 2, 0x1406, 0, 0, corners)
    pixels = (C.c_ubyte * (panel[0] * panel[1] * 4))()
    wanted = [image.convert("RGB").resize((100, 160), Image.Resampling.BOX) for image in turned]
    sources = []
    for name in names:
        print("start", name, sep="\t", flush=True)
        begun = time.monotonic()
        try:
            plain, _, less = name.partition("/")
            drawn = [side // int(less or 1) for side in panel]
            gl.glViewport(0, 0, *drawn)
            for unit, image in enumerate(turned):
                gl.glActiveTexture(0x84C0 + unit)
                sources.append(texture(gl, *drawn, image.resize(drawn, Image.Resampling.BOX).tobytes()))
            begun = time.monotonic()
            made = program(gl, gltransitions.source(plain, TURN, WIDTH / HEIGHT))
            gl.glUseProgram(made)
            for key, value in ((b"my_first", 0), (b"my_second", 1)):
                gl.glUniform1i(gl.glGetUniformLocation(made, key), value)
            for key in (b"my_part_a", b"my_part_b"):
                gl.glUniform4f(gl.glGetUniformLocation(made, key), 0, 0, 1, 1)
            progress, spent, away = gl.glGetUniformLocation(made, b"progress"), [], []
            gl.glUniform1f(progress, 0.01)
            gl.glDrawArrays(5, 0, 4)        # the first picture completes the preparation
            gl.glFinish()
            ready = time.monotonic() - begun
            for moment in MOMENTS:
                gl.glUniform1f(progress, moment)
                tries = []
                while len(tries) < 3 and sum(tries) < 0.25:
                    before = time.monotonic()
                    gl.glDrawArrays(5, 0, 4)
                    gl.glFinish()
                    tries.append(time.monotonic() - before)
                spent.append(sorted(tries)[(len(tries) - 1) // 2])
                if spent[-1] > 0.4:
                    break       # far too slow; the chip may even have given up on it
                if moment in (0, 1):
                    gl.glReadPixels(0, 0, *drawn, 0x1908, 0x1401, pixels)
                    got = Image.frombuffer("RGBA", drawn, pixels, "raw", "RGBA", 0, 1).convert("RGB")
                    got = got.resize((100, 160), Image.Resampling.BOX)
                    away.append(max(ImageStat.Stat(ImageChops.difference(got, wanted[moment])).mean))
            gl.glDeleteProgram(made)
            while sources:
                gl.glDeleteTextures(1, C.byref(sources.pop()))
            error = gl.glGetError()
            verdict = "ok"
            if error:
                verdict = f"graphics error {error:#x}"
            elif spent[-1] > 0.4:
                verdict = "too slow"
            elif max(away) > 6:
                verdict = f"does not {'start' if away[0] > 6 else 'end'} with the plain photo"
            print(name, verdict, f"{1 / max(spent):.1f}", f"{ready:.2f}",
                  f"{len(spent) / sum(spent):.1f}", sep="\t", flush=True)
            if error or spent[-1] > 1:
                sys.exit(1)     # go on with a fresh start
        except (ValueError, OSError) as problem:
            print(name, " ".join(str(problem).split())[:150], "0", "0", "0", sep="\t", flush=True)


def main(device, results, names):
    names = names or sorted(gltransitions.available())
    known = set()
    if os.path.exists(results):
        with open(results) as file:
            known = {line.split("\t")[0] for line in file}
    left = [name for name in names if name not in known]
    with open(results, "a") as file:
        while left:
            run = subprocess.Popen([sys.executable, __file__, "worker", device, *left[:40]],
                                   stdout=subprocess.PIPE, text=True)
            current = None
            for line in run.stdout:
                if line.startswith("start\t"):
                    current = line.split("\t")[1].strip()
                    continue
                file.write(line)
                file.flush()
                left.remove(current)
                current = None
            code = run.wait()
            if current:         # it stopped in the middle of this one
                file.write(f"{current}\tstopped the test program ({code})\t0\t0\t0\n")
                left.remove(current)
            elif code and left and len(known) == 0 and file.tell() == 0:
                sys.exit("the test program does not start")
    print("FINISHED", len(names), "effects")


if sys.argv[1] == "worker":
    worker(sys.argv[2], sys.argv[3:])
else:
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
