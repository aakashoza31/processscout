import sand3d as s3d

BOTTOM_HALF_WIDTH = 16.57
SHOULDER_X = 26.5
SHOULDER_Y = 11.22
SLOPE_TOP_X = 10.69
SLOPE_TOP_Y = 140.0
TOP_Y = 185.0
EXTRUSION_DEPTH = 410.0
EXTRUSION_OFFSET = 25.0
ARC_MID_X = 24.06
ARC_MID_Y = 3.37

profile = s3d.poly([
    (0, -92.5),
    (BOTTOM_HALF_WIDTH, -92.5),
    s3d.arc(through=(ARC_MID_X, ARC_MID_Y - 92.5), to=(SHOULDER_X, SHOULDER_Y - 92.5)),
    (SLOPE_TOP_X, SLOPE_TOP_Y - 92.5),
    (SLOPE_TOP_X, TOP_Y - 92.5),
    (-SLOPE_TOP_X, TOP_Y - 92.5),
    (-SLOPE_TOP_X, SLOPE_TOP_Y - 92.5),
    (-SHOULDER_X, SHOULDER_Y - 92.5),
    s3d.arc(through=(-ARC_MID_X, ARC_MID_Y - 92.5), to=(-BOTTOM_HALF_WIDTH, -92.5)),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
