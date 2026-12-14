import sand3d as s3d

LEFT_X = -40.4
LEFT_INNER_X = -15.0
RIGHT_INNER_X = 10.4
RIGHT_X = 35.8
BOTTOM_Y = -30.37
NOTCH_Y = -4.97
TOP_Y = 20.43
DEPTH = 50.8

profile = s3d.poly([
    (LEFT_X, BOTTOM_Y),
    (RIGHT_X, BOTTOM_Y),
    (RIGHT_X, TOP_Y),
    (RIGHT_INNER_X, TOP_Y),
    (RIGHT_INNER_X, NOTCH_Y),
    (LEFT_INNER_X, NOTCH_Y),
    (LEFT_INNER_X, TOP_Y),
    (LEFT_X, TOP_Y),
])
part = s3d.extrude("U_profile", profile, DEPTH)
