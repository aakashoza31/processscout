import sand3d as s3d

POINT_TOP_Y = 51.3
POINT_UPPER_RIGHT_X = 2.61
POINT_UPPER_RIGHT_Y = 16.16
POINT_RIGHT_X = 20.08
POINT_LOWER_Y = -19.98
POINT_LEFT_X = -21.29
THICKNESS = 1.143

outline = s3d.spline([
    (0, POINT_TOP_Y),
    (POINT_UPPER_RIGHT_X, POINT_UPPER_RIGHT_Y),
    (POINT_RIGHT_X, 0),
    (0, POINT_LOWER_Y),
    (POINT_LEFT_X, 0),
], closed=True)
part = s3d.extrude("Extruded fitted spline", outline, THICKNESS)