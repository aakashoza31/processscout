import sand3d as s3d

HALF_BASE = 455.15
SIDE_TOP_X = 778.44
SIDE_TOP_Y = 780.49
CROWN_X = 323.29
CROWN_Y = 1235.64
ARC_SIDE_MID_X = 877.54
ARC_SIDE_MID_Y = 282.24
THICKNESS = 30
OFFSET = 25.4
ARC_TOP_MID_Y = 1369.55

profile = s3d.poly([
    (-HALF_BASE, 0),
    (HALF_BASE, 0),
    s3d.arc(through=(ARC_SIDE_MID_X, ARC_SIDE_MID_Y), to=(SIDE_TOP_X, SIDE_TOP_Y)),
    (CROWN_X, CROWN_Y),
    s3d.arc(through=(0, ARC_TOP_MID_Y), to=(-CROWN_X, CROWN_Y)),
    (-SIDE_TOP_X, SIDE_TOP_Y),
    s3d.arc(through=(-ARC_SIDE_MID_X, ARC_SIDE_MID_Y), to=(-HALF_BASE, 0)),
])
arch = s3d.extrude("ProfileExtrusion", profile, THICKNESS)