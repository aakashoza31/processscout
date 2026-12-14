import sand3d as s3d

ELLIPSE_CENTER_X = -23.99
ELLIPSE_CENTER_Y = 9.7
ELLIPSE_MAJOR_RADIUS = 68.69
ELLIPSE_MINOR_RADIUS = 48.41
EXTRUSION_DEPTH = 25.4
# Rounded sketch control coordinates (mm) for the closed spline outlines.
FIRST_SPLINE_POINTS = [(-79.60, 35.63), (-70.87, 66.50), (-51.25, 47.08)]
SECOND_SPLINE_POINTS = [(-12.02, -13.90), (-3.30, 16.96), (16.33, -2.45)]

base = s3d.at(s3d.extrude("EllipticalBase", s3d.ellipse(2 * ELLIPSE_MAJOR_RADIUS, 2 * ELLIPSE_MINOR_RADIUS), EXTRUSION_DEPTH), x=ELLIPSE_CENTER_X, y=ELLIPSE_CENTER_Y)
first = s3d.extrude("SplineAddition1", s3d.spline(FIRST_SPLINE_POINTS, closed=True), EXTRUSION_DEPTH)
second = s3d.extrude("SplineAddition2", s3d.spline(SECOND_SPLINE_POINTS, closed=True), EXTRUSION_DEPTH)
s3d.join(base, first, second)
s3d.transform(base, x=-ELLIPSE_CENTER_X, y=-13.896)