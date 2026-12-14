import sand3d as s3d

HALF_WIDTH = 15
BASE_HEIGHT = 5
INNER_WIDTH = 3
TOP_HEIGHT = 20
EXTRUSION_DEPTH = 470
ARC_MID_X = 5.8
ARC_MID_Y = 15.55
ARC_END_Y = 8.8

profile = s3d.poly([
    (0, -10),
    (-HALF_WIDTH, -10),
    (-HALF_WIDTH, BASE_HEIGHT - 10),
    (-INNER_WIDTH, BASE_HEIGHT - 10),
    (-INNER_WIDTH, ARC_END_Y - 10),
    s3d.arc(through=(-ARC_MID_X, ARC_MID_Y - 10), to=(0, TOP_HEIGHT - 10)),
    s3d.arc(through=(ARC_MID_X, ARC_MID_Y - 10), to=(INNER_WIDTH, ARC_END_Y - 10)),
    (INNER_WIDTH, BASE_HEIGHT - 10),
    (HALF_WIDTH, BASE_HEIGHT - 10),
    (HALF_WIDTH, -10),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)