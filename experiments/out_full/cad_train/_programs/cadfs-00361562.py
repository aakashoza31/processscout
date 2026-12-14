import sand3d as s3d

TOP_HALF_LENGTH = 50.0
TOP_Y = 5.0
TIP_X = 62.0
BOTTOM_Y = -5.0
BOTTOM_HALF_LENGTH = 48.19
SIDE_ARC_START_X = 51.39
SIDE_ARC_START_Y = -3.84
SIDE_ARC_MID_X = 49.89
SIDE_ARC_MID_Y = -4.7
THICKNESS = 1.5

outline = s3d.poly([
    (-TOP_HALF_LENGTH, TOP_Y),
    (TOP_HALF_LENGTH, TOP_Y),
    (TIP_X, TOP_Y),
    (SIDE_ARC_START_X, SIDE_ARC_START_Y),
    s3d.tangent_arc((BOTTOM_HALF_LENGTH, BOTTOM_Y)),
    (-BOTTOM_HALF_LENGTH, BOTTOM_Y),
    s3d.tangent_arc((-SIDE_ARC_START_X, SIDE_ARC_START_Y)),
    (-TIP_X, TOP_Y),
])
plate = s3d.extrude("GUFO_plate", outline, THICKNESS)