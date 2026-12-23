# Draws with the graphics chip into memory (nothing on screen) and checks the pixels.
import ctypes as C, os, sys, time
node = sys.argv[1]; W, H = 800, 1280
gbm, egl, gl = (C.CDLL(n) for n in ("libgbm.so.1", "libEGL.so.1", "libGLESv2.so.2"))
P, I, U, F = C.c_void_p, C.c_int, C.c_uint, C.c_float
gbm.gbm_create_device.restype = P
egl.eglGetPlatformDisplay.restype = egl.eglCreateContext.restype = P
egl.eglGetPlatformDisplay.argtypes = [U, P, P]
egl.eglInitialize.argtypes = [P, P, P]; egl.eglChooseConfig.argtypes = [P, P, P, I, P]
egl.eglCreateContext.argtypes = [P, P, P, P]; egl.eglMakeCurrent.argtypes = [P] * 4
gl.glGetString.restype = C.c_char_p; gl.glClearColor.argtypes = [F] * 4
gl.glUniform1f.argtypes = [I, F]; gl.glVertexAttribPointer.argtypes = [U, I, U, C.c_ubyte, I, P]
gl.glTexImage2D.argtypes = [U, I, I, I, I, I, U, U, P]; gl.glReadPixels.argtypes = [I, I, I, I, U, U, P]
say = lambda *a: print(*a, flush=True)
fd = os.open(node, os.O_RDWR); dev = gbm.gbm_create_device(fd)
d = egl.eglGetPlatformDisplay(0x31D7, dev, None); assert d and egl.eglInitialize(d, None, None), "EGL did not start"
egl.eglBindAPI(0x30A0); cfg, n = P(), I()
assert egl.eglChooseConfig(d, (I * 5)(0x3033, 0, 0x3040, 4, 0x3038), C.byref(cfg), 1, C.byref(n)) and n.value, "no config"
ctx = egl.eglCreateContext(d, cfg, None, (I * 3)(0x3098, 2, 0x3038)); assert ctx, "no context"
assert egl.eglMakeCurrent(d, None, None, ctx), "context refused"
name = gl.glGetString(0x1F01).decode(); say("renderer:", name, "|", gl.glGetString(0x1F02).decode())
if "llvmpipe" in name or "softpipe" in name: sys.exit("NOT the graphics chip: the processor is drawing")
def texture(w, h, data):
    t = U(); gl.glGenTextures(1, C.byref(t)); gl.glBindTexture(0xDE1, t)
    for k, v in ((0x2801, 0x2601), (0x2800, 0x2601), (0x2802, 0x812F), (0x2803, 0x812F)): gl.glTexParameteri(0xDE1, k, v)
    gl.glTexImage2D(0xDE1, 0, 0x1908, w, h, 0, 0x1908, 0x1401, data); return t
target = texture(W, H, None); fbo = U(); gl.glGenFramebuffers(1, C.byref(fbo)); gl.glBindFramebuffer(0x8D40, fbo)
gl.glFramebufferTexture2D(0x8D40, 0x8CE0, 0xDE1, target, 0)
assert gl.glCheckFramebufferStatus(0x8D40) == 0x8CD5, "no drawing target"
gl.glViewport(0, 0, W, H); pix = (C.c_ubyte * (W * H * 4))()
def read(): gl.glReadPixels(0, 0, W, H, 0x1908, 0x1401, pix)
def at(x, y): o = (y * W + x) * 4; return tuple(pix[o:o + 3])
near = lambda a, b: all(abs(p - q) <= 6 for p, q in zip(a, b))
gl.glClearColor(1, 0.5, 0, 1); gl.glClear(0x4000); read(); ok = near(at(5, 5), (255, 128, 0)) and near(at(790, 1270), (255, 128, 0))
say("fill:", at(400, 640), "CORRECT" if ok else "WRONG")
def shader(kind, src):
    s = gl.glCreateShader(kind); gl.glShaderSource(s, 1, (C.c_char_p * 1)(src), None); gl.glCompileShader(s)
    r = I(); gl.glGetShaderiv(s, 0x8B81, C.byref(r)); assert r.value, "shader refused"; return s
prog = gl.glCreateProgram()
# the picture is turned a quarter, as the sideways screen needs
gl.glAttachShader(prog, shader(0x8B31, b"attribute vec2 p;varying vec2 t;void main(){t=vec2(p.y,1.0-p.x);gl_Position=vec4(p*2.0-1.0,0.0,1.0);}"))
gl.glAttachShader(prog, shader(0x8B30, b"precision mediump float;varying vec2 t;uniform sampler2D a,b;uniform float m;void main(){gl_FragColor=mix(texture2D(a,t),texture2D(b,t),m);}"))
gl.glBindAttribLocation(prog, 0, b"p"); gl.glLinkProgram(prog); r = I(); gl.glGetProgramiv(prog, 0x8B82, C.byref(r)); assert r.value, "link failed"
gl.glUseProgram(prog); quad = (F * 8)(0, 0, 1, 0, 0, 1, 1, 1)
gl.glEnableVertexAttribArray(0); gl.glVertexAttribPointer(0, 2, 0x1406, 0, 0, quad)
w, h = 1280, 800; left = bytes((255, 0, 0, 255)) * (w // 2) + bytes((0, 0, 255, 255)) * (w // 2)
a0 = time.monotonic(); one = texture(w, h, left * h); gl.glFinish(); say(f"load a photo: {(time.monotonic() - a0) * 1000:.0f} ms")
two = texture(w, h, bytes((0, 255, 0, 255)) * (w * h))
for unit, t, n in ((0, one, b"a"), (1, two, b"b")):
    gl.glActiveTexture(0x84C0 + unit); gl.glBindTexture(0xDE1, t); gl.glUniform1i(gl.glGetUniformLocation(prog, n), unit)
m = gl.glGetUniformLocation(prog, b"m")
def frame(v): gl.glUniform1f(m, v); gl.glDrawArrays(5, 0, 4); gl.glFinish()
frame(0.5); read(); ok = near(at(400, 100), (128, 128, 0)) and near(at(400, 1180), (0, 128, 128))
say("turned crossfade:", at(400, 100), at(400, 1180), "CORRECT" if ok else "WRONG")
a0 = time.monotonic(); k = 0
while time.monotonic() - a0 < 4: frame((k % 50) / 50); k += 1
say(f"turned crossfade: {k / (time.monotonic() - a0):.0f} pictures/s")
a0 = time.monotonic(); [read() for _ in range(5)]; say(f"copy a picture back to normal memory: {(time.monotonic() - a0) * 200:.0f} ms")
say("graphics errors:", gl.glGetError())
