import sand3d as s3d

X_RIGHT = 38.07
X_LEFT_UPPER = -44.57
X_LEFT_LOWER = -75.21
X_BOTTOM = -50.83
Z_BOTTOM = -56.9
Z_LEFT_LOWER_TOP = -55.56
Z_STEP = -18.42
Z_ZERO = 0.0
Z_TOP = 40.7
DEPTH = 25.4

profile = s3d.poly([(X_BOTTOM, Z_BOTTOM), (X_RIGHT, Z_BOTTOM), (X_RIGHT, Z_STEP), (X_RIGHT, Z_ZERO), (X_RIGHT, Z_TOP), (X_LEFT_UPPER, Z_TOP), (X_LEFT_UPPER, Z_ZERO), (X_LEFT_LOWER, Z_ZERO), (X_LEFT_LOWER, Z_LEFT_LOWER_TOP)])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH, both=True)
s3d.at(part, x=(X_LEFT_LOWER + X_RIGHT) / 2, y=0, z=-Z_BOTTOM, rx=90)