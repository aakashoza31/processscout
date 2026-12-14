import sand3d as s3d
TOP_Y = 34.37
BOTTOM_Y = 0.0
LEFT_X = -38.0
ARC_END_X = -23.68
ARC_END_Y = 14.89
ARC_MID_X = -34.94
ARC_MID_Y = 11.39
UPPER_LEFT_Y = 33.8
EXTRUSION_DEPTH = 25.4

profile = s3d.poly([
    (19, TOP_Y / 2),
    (19, -TOP_Y / 2),
    (LEFT_X + 19, -TOP_Y / 2),
    s3d.arc(through=(ARC_MID_X + 19, ARC_MID_Y - TOP_Y / 2), to=(ARC_END_X + 19, ARC_END_Y - TOP_Y / 2)),
    (ARC_END_X + 19, UPPER_LEFT_Y - TOP_Y / 2),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)