import sand3d as s3d

X_LEFT = -38.72
X_RIGHT = 37.48
X_STEP = 12.08
Y_BOTTOM = -47.2
Y_STEP = -21.8
Y_TOP = 15.63
EXTRUSION_DEPTH = 38.1
FRONT_OFFSET = 0.0

profile = s3d.poly([(X_LEFT, Y_BOTTOM), (X_RIGHT, Y_BOTTOM), (X_RIGHT, Y_STEP), (X_STEP, Y_STEP), (X_STEP, Y_TOP), (X_LEFT, Y_TOP)])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, x=(X_LEFT + X_RIGHT) / 2, y=(Y_BOTTOM + Y_TOP) / 2, z=FRONT_OFFSET)