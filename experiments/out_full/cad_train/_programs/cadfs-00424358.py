import sand3d as s3d

AXIS_X = 15.0
BOTTOM_X = -5.0
BOTTOM_Y = 0.0
WALL_Y = 1.0
TOP_Y = 21.98
OUTER_ARC_START_X = -1.47
OUTER_ARC_MID_X = -2.03
OUTER_ARC_MID_Y = 12.2
OUTER_ARC_END_X = -7.53
INNER_ARC_MID_X = -0.0296
INNER_ARC_MID_Y = 11.55
INNER_ARC_END_X = -5.0

profile = s3d.poly([
    (AXIS_X - BOTTOM_X, WALL_Y),
    (AXIS_X - BOTTOM_X, BOTTOM_Y),
    (AXIS_X, BOTTOM_Y),
    s3d.arc(through=(AXIS_X - INNER_ARC_MID_X, INNER_ARC_MID_Y), to=(AXIS_X - INNER_ARC_END_X, TOP_Y)),
    (AXIS_X - OUTER_ARC_END_X, TOP_Y),
    s3d.arc(through=(AXIS_X - OUTER_ARC_MID_X, OUTER_ARC_MID_Y), to=(AXIS_X - OUTER_ARC_START_X, WALL_Y)),
])
s3d.revolve("RevolvedProfile", profile)