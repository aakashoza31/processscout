import sand3d as s3d

X_LEFT = -288.39
X_RIGHT = 277.61
Y_BOTTOM = -152.46
Y_LEFT_TOP = -22.46
Y_TOP = 117.54
X_NECK_LEFT = -45.39
Y_NECK_BOTTOM = -22.46
X_ARC1_END = -1.97
Y_ARC1_END = 17.54
X_ARC1_MID = -14.86
Y_ARC1_MID = -12.03
Y_NECK_TOP = 77.54
X_ARC2_END = 23.2
X_ARC2_MID = 4.08
Y_ARC2_MID = 101.65
DEPTH = 36.0

CENTER_X = (X_LEFT + X_RIGHT) / 2
CENTER_Y = (Y_BOTTOM + Y_TOP) / 2
# Outline points are the source sketch vertices, translated to centre its bounding box.
profile = s3d.poly([
    (X_LEFT - CENTER_X, Y_BOTTOM - CENTER_Y),
    (X_RIGHT - CENTER_X, Y_BOTTOM - CENTER_Y),
    (X_RIGHT - CENTER_X, Y_TOP - CENTER_Y),
    (X_ARC2_END - CENTER_X, Y_TOP - CENTER_Y),
    s3d.arc(through=(X_ARC2_MID - CENTER_X, Y_ARC2_MID - CENTER_Y), to=(X_ARC1_END - CENTER_X, Y_NECK_TOP - CENTER_Y)),
    (X_ARC1_END - CENTER_X, Y_ARC1_END - CENTER_Y),
    s3d.arc(through=(X_ARC1_MID - CENTER_X, Y_ARC1_MID - CENTER_Y), to=(X_NECK_LEFT - CENTER_X, Y_NECK_BOTTOM - CENTER_Y)),
    (X_LEFT - CENTER_X, Y_LEFT_TOP - CENTER_Y),
])
part = s3d.extrude("ExtrudedSketch", profile, DEPTH)