import sand3d as s3d

BASE_LENGTH = 114.3
PROFILE_HEIGHT = 57.15
TOP_FLAT_LENGTH = 84.77
SLANT_START_X = 90.58
SLANT_START_Y = 53.38
ARC_MID_X = 88.23
ARC_MID_Y = 56.12
DEPTH = 12.7

profile = s3d.poly([
    (0, 0),
    (BASE_LENGTH, 0),
    (SLANT_START_X, SLANT_START_Y),
    s3d.arc(through=(ARC_MID_X, ARC_MID_Y), to=(TOP_FLAT_LENGTH, PROFILE_HEIGHT)),
    (0, PROFILE_HEIGHT),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)
s3d.at(part, x=-BASE_LENGTH / 2)