import sand3d as s3d

X_LEFT = -71.98
X_INNER = 33.42
X_RIGHT = 74.19
Y_BOTTOM = -53.85
Y_STEP = 19.5
Y_TOP = 43.44
EXTRUSION_DEPTH = 25.4

profile = s3d.poly([(X_LEFT, Y_TOP), (X_INNER, Y_TOP), (X_INNER, Y_STEP), (X_RIGHT, Y_STEP), (X_RIGHT, Y_BOTTOM), (X_LEFT, Y_BOTTOM)])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_BOTTOM + Y_TOP) / 2)