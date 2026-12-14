import sand3d as s3d

X_LEFT = -58.96
X_STEP = -14.3
X_RIGHT = 23.39
Y_TOP = 49.78
Y_MID = 35.83
Y_BOTTOM = 19.76
EXTRUSION_DEPTH = 76.2

profile = s3d.poly([
    (X_LEFT, Y_TOP),
    (X_STEP, Y_TOP),
    (X_STEP, Y_MID),
    (X_RIGHT, Y_MID),
    (X_RIGHT, Y_BOTTOM),
    (X_LEFT, Y_BOTTOM),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, x=(X_LEFT + X_RIGHT) / 2, y=(Y_BOTTOM + Y_TOP) / 2)