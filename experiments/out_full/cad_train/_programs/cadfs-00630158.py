import sand3d as s3d

ARC_START_X = 40.39
ARC_START_Y = -4.03
ARC_MID_X = 44.86
ARC_MID_Y = -2.41
ARC_END_X = 46.75
ARC_END_Y = 1.96
TOP_LEFT_X = -44.09
TOP_Y = 1.96
LEFT_BOTTOM_Y = 1.04
EXTRUSION_DEPTH = 80
EXTRUSION_OFFSET = 25
ARC_SEGMENTS = 32

profile = s3d.poly([
    (ARC_START_X, ARC_START_Y),
    s3d.arc(through=(ARC_MID_X, ARC_MID_Y), to=(ARC_END_X, ARC_END_Y)),
    (TOP_LEFT_X, TOP_Y),
    (TOP_LEFT_X, LEFT_BOTTOM_Y),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)