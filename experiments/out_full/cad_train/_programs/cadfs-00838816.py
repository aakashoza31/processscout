import sand3d as s3d

LEFT_X = -123.825
RIGHT_X = 174.625
THICKNESS = 3.175
OFFSET = 25.4

# Fitted lower-edge spline control points (millimetres), shifted so the finished profile is centred on x=0.
LOWER_CURVE_POINTS = [(-148.65, 0.0), (-148.65, -28.13), (-120.84, -81.40), (-81.98, -88.27), (-47.61, -78.36), (-24.83, -75.40), (18.10, -90.56), (67.25, -114.30), (141.38, -65.98), (149.80, 0.0)]
UPPER_CURVE_POINTS = [(x, -y) for x, y in LOWER_CURVE_POINTS]
outline = s3d.poly([s3d.spline(LOWER_CURVE_POINTS, tangents=((0.0, -1.0), (49.21, 458.31))), *reversed(UPPER_CURVE_POINTS[1:-1])])
part = s3d.extrude("ExtrudedSpline", outline, THICKNESS)