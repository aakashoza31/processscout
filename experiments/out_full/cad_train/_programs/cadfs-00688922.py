import sand3d as s3d

LEFT_X = -40.96
RIGHT_X = 0.0
BOTTOM_Y = 0.0
TOP_Y = 40.58
ARC_END_X = -20.34
ARC_START_Y = 13.65
ARC_MID_X = -23.93
ARC_MID_Y = 21.97
EXTRUSION_DEPTH = 50.8

profile = s3d.poly([
    (LEFT_X - (LEFT_X + RIGHT_X) / 2, BOTTOM_Y),
    (RIGHT_X - (LEFT_X + RIGHT_X) / 2, BOTTOM_Y),
    (RIGHT_X - (LEFT_X + RIGHT_X) / 2, TOP_Y),
    (ARC_END_X - (LEFT_X + RIGHT_X) / 2, TOP_Y),
    s3d.arc(through=(ARC_MID_X - (LEFT_X + RIGHT_X) / 2, ARC_MID_Y), to=(LEFT_X - (LEFT_X + RIGHT_X) / 2, ARC_START_Y)),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
