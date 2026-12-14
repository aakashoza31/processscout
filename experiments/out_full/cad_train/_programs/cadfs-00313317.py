import sand3d as s3d

X_LEFT = -53.09
X_RIGHT = 45.35
Y_BOTTOM = -18.91
Y_BASE = 23.28
STEP_WIDTH = 25.4
STEP_HEIGHT = 25.4
EXTRUSION_DEPTH = 38.1

X_INNER_LEFT = X_LEFT + STEP_WIDTH
X_INNER_RIGHT = X_RIGHT - STEP_WIDTH
Y_TOP = Y_BASE + STEP_HEIGHT

profile = s3d.poly([
    (X_LEFT, Y_BOTTOM),
    (X_RIGHT, Y_BOTTOM),
    (X_RIGHT, Y_BASE),
    (X_INNER_RIGHT, Y_BASE),
    (X_INNER_RIGHT, Y_TOP),
    (X_INNER_LEFT, Y_TOP),
    (X_INNER_LEFT, Y_BASE),
    (X_LEFT, Y_BASE),
])
solid = s3d.extrude("SteppedSolid", profile, EXTRUSION_DEPTH)
s3d.at(solid, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_BOTTOM + Y_TOP) / 2)