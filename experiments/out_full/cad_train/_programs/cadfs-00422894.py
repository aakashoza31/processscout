import sand3d as s3d

X_LEFT = -48.99
X_STEP = -32.22
X_RAMP_START = -25.65
X_RAMP_END = 12.17
X_UPPER_RIGHT = 20.71
X_RIGHT = 42.74
Y_BASE = 0.0
Y_STEP = 20.06
Y_RAMP_TOP = 29.59
Y_RIGHT_LOWER = 11.18
EXTRUSION_DEPTH = 25.0

profile = s3d.poly([
    (X_LEFT, Y_BASE),
    (X_LEFT, Y_STEP),
    (X_STEP, Y_STEP),
    (X_RAMP_START, Y_RAMP_TOP),
    (X_RAMP_END, Y_RAMP_TOP),
    (X_UPPER_RIGHT, Y_RIGHT_LOWER),
    (X_RIGHT, Y_RIGHT_LOWER),
    (X_RIGHT, Y_BASE),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_BASE + Y_RAMP_TOP) / 2)