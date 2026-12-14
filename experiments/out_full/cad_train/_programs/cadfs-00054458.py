import sand3d as s3d

LEFT_X = -22.14
LEFT_TOP_Y = 34.61
ARC_MID_X = -0.56
ARC_MID_Y = 31.25
RIGHT_TOP_X = 21.02
RIGHT_TOP_Y = 34.61
RIGHT_BOTTOM_X = 21.3
BOTTOM_Y = -14.15
DEPTH = 6.35

profile = s3d.poly([
    (LEFT_X, LEFT_TOP_Y),
    s3d.arc(through=(ARC_MID_X, ARC_MID_Y), to=(RIGHT_TOP_X, RIGHT_TOP_Y)),
    (RIGHT_BOTTOM_X, 0),
    (0, BOTTOM_Y),
    (LEFT_X, 0),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)