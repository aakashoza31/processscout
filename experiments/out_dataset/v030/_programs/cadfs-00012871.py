import sand3d as s3d

LEFT_X = -140.0
BOTTOM_Y = 0.0
LEFT_TOP_Y = 180.58
RIGHT_ARC_START_Y = 94.98
ARC_END_X = -4.19
ARC_END_Y = 103.12
ARC_MID_X = -1.11
ARC_MID_Y = 99.56
UPPER_SLOPE_END_X = -124.19
UPPER_SLOPE_END_Y = 188.72
TOP_LEFT_X = -140.0
TOP_LEFT_Y = 200.0
DEPTH = 20.0
CHAMFER_WIDTH = 5.0
ARC_CENTER_X = -10.04
ARC_CENTER_Y = 94.992
ARC_RADIUS = 10.04
ARC_START_ANGLE = 0.0
ARC_END_ANGLE = 54.1
SLOPE_CHAMFER_X = -128.263
SLOPE_CHAMFER_Y = 191.633
TOP_CHAMFER_Y = 195.0

# The named arc and bevel coordinates are the derived sketch geometry.
profile = s3d.poly([
    (LEFT_X, BOTTOM_Y),
    (0.0, BOTTOM_Y),
    (0.0, RIGHT_ARC_START_Y),
    s3d.arc(center=(ARC_CENTER_X, ARC_CENTER_Y), r=ARC_RADIUS, start=ARC_START_ANGLE, end=ARC_END_ANGLE),
    (UPPER_SLOPE_END_X, UPPER_SLOPE_END_Y),
    (SLOPE_CHAMFER_X, SLOPE_CHAMFER_Y),
    (TOP_LEFT_X, TOP_CHAMFER_Y),
    (LEFT_X, LEFT_TOP_Y),
])
part = s3d.extrude("ParametricChamferedExtrusion", profile, DEPTH)
s3d.at(part, x=70.0, y=-97.5, z=0.0)