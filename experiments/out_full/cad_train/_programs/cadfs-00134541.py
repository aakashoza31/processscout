import sand3d as s3d

X_LEFT = -30.38
X_RIGHT = 87.1
X_INNER_RIGHT = 55.35
X_INNER_LEFT = 1.37
Y_TOP = 14.49
Y_STEP = -17.26
Y_BOTTOM = -68.06
EXTRUSION_DEPTH = 12.7

CENTER_X = (X_LEFT + X_RIGHT) / 2
CENTER_Y = (Y_TOP + Y_BOTTOM) / 2
# Profile corners in source order, translated to centre its bounding box.
PROFILE_POINTS = [
    (X_LEFT - CENTER_X, Y_TOP - CENTER_Y),
    (X_RIGHT - CENTER_X, Y_TOP - CENTER_Y),
    (X_RIGHT - CENTER_X, Y_STEP - CENTER_Y),
    (X_INNER_RIGHT - CENTER_X, Y_STEP - CENTER_Y),
    (X_INNER_RIGHT - CENTER_X, Y_BOTTOM - CENTER_Y),
    (X_INNER_LEFT - CENTER_X, Y_BOTTOM - CENTER_Y),
    (X_INNER_LEFT - CENTER_X, Y_STEP - CENTER_Y),
    (X_LEFT - CENTER_X, Y_STEP - CENTER_Y),
]
profile = s3d.poly(PROFILE_POINTS)
s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)