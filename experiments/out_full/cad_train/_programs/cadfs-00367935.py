import sand3d as s3d

LEFT_X = -179.39
RIGHT_X = 169.86
BOTTOM_Y = -174.85
TOP_Y = 244.25
THICKNESS = 12.7
EDGE_RADIUS = 5.08
NOTCH_DEPTH = 12.7
NOTCH_RIGHT_X = 68.26
NOTCH_LEFT_X = 55.56
ARC_MID_X = 59.28
ARC_MID_Y = 235.26

plate = s3d.extrude("ParametricPlate", s3d.poly([
    (LEFT_X, BOTTOM_Y),
    (RIGHT_X, BOTTOM_Y),
    (RIGHT_X, TOP_Y),
    (NOTCH_RIGHT_X, TOP_Y - NOTCH_DEPTH),
    s3d.spline([(64.8, 232.2), (ARC_MID_X, ARC_MID_Y), (56.7, 238.8)], tangents=((-1, 0), (-1, 0))),
    (NOTCH_LEFT_X, TOP_Y),
    (LEFT_X, TOP_Y),
]), THICKNESS)
