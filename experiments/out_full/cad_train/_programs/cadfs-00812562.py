import sand3d as s3d

HALF_WIDTH = 55.0
SHOULDER_X = 54.0
INNER_X = 40.7
INNER_TOP_X = 39.7
BOTTOM_Y = 0.0
WEB_Y = 1.0
ARC_START_Y = 7.65
TOP_Y = 12.97
ARC_MID_X = 47.35
DEPTH = 50.0
EXTRUSION_OFFSET = 25.0

profile = s3d.poly([
    (-INNER_TOP_X, WEB_Y),
    (INNER_TOP_X, WEB_Y),
    (INNER_TOP_X, TOP_Y),
    (INNER_X, TOP_Y),
    (INNER_X, ARC_START_Y),
    s3d.arc(center=(ARC_MID_X, ARC_START_Y), r=ARC_MID_X - INNER_X, start=180, end=360),
    (SHOULDER_X, TOP_Y),
    (HALF_WIDTH, TOP_Y),
    (HALF_WIDTH, BOTTOM_Y),
    (-HALF_WIDTH, BOTTOM_Y),
    (-HALF_WIDTH, TOP_Y),
    (-SHOULDER_X, TOP_Y),
    (-SHOULDER_X, ARC_START_Y),
    s3d.arc(center=(-ARC_MID_X, ARC_START_Y), r=ARC_MID_X - INNER_X, start=180, end=0),
    (-INNER_X, TOP_Y),
    (-INNER_TOP_X, TOP_Y),
])
s3d.extrude("ExtrudedProfile", profile, DEPTH, on=s3d.Frame((0, 0, EXTRUSION_OFFSET - DEPTH / 2)))