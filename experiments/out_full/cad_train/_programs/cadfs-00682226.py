import sand3d as s3d

X_LEFT = -58.15
X_STEP = 8.88
X_RIGHT = 37.33
Y_TOP_LEFT = 48.6
Y_BOTTOM = -32.75
Y_TOP_INNER = 47.83
EXTRUDE_DEPTH = 76.2

X_MID = (X_LEFT + X_RIGHT) / 2
Y_MID = (Y_BOTTOM + Y_TOP_LEFT) / 2
# The source outline, translated so its bounding-box centre is the origin.
profile = s3d.poly([
    (X_LEFT - X_MID, Y_TOP_LEFT - Y_MID),
    (X_LEFT - X_MID, Y_BOTTOM - Y_MID),
    (X_STEP - X_MID, Y_BOTTOM - Y_MID),
    (X_RIGHT - X_MID, Y_BOTTOM - Y_MID),
    (0 - X_MID, 0 - Y_MID),
    (0 - X_MID, Y_TOP_INNER - Y_MID),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUDE_DEPTH)