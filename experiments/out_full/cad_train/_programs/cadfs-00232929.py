import sand3d as s3d
LEFT_X = -24.25
RIGHT_X = 24.25
LEFT_NECK_X = -14.95
RIGHT_NECK_X = 14.78
NECK_HALF_WIDTH = 4.0
LEFT_HOLE_X = -17.52
RIGHT_HOLE_X = 17.48
LEFT_HOLE_RADIUS = 2.1
RIGHT_HOLE_RADIUS = 1.65
THICKNESS = 4.0
# Quadratic Bezier runs represented by cubic spline endpoints and matching endpoint tangents, in mm.
body = s3d.extrude("Body", s3d.poly([
    s3d.spline([(LEFT_X, 0), (LEFT_NECK_X, -NECK_HALF_WIDTH)], tangents=((7.66, -7.82), (10.94, -0.18))),
    s3d.spline([(LEFT_NECK_X, -NECK_HALF_WIDTH), (RIGHT_NECK_X, -NECK_HALF_WIDTH)], tangents=((29.73, 5.00), (29.73, -5.00))),
    s3d.spline([(RIGHT_NECK_X, -NECK_HALF_WIDTH), (RIGHT_X, 0)], tangents=((11.18, -0.05), (7.58, 8.05))),
    s3d.spline([(RIGHT_X, 0), (RIGHT_NECK_X, NECK_HALF_WIDTH)], tangents=((-7.79, 7.98), (-11.15, 0.02))),
    s3d.spline([(RIGHT_NECK_X, NECK_HALF_WIDTH), (LEFT_NECK_X, NECK_HALF_WIDTH)], tangents=((-29.73, -5.00), (-29.73, 5.00))),
    s3d.spline([(LEFT_NECK_X, NECK_HALF_WIDTH), (LEFT_X, 0)], tangents=((-10.96, 0.14), (-7.64, -8.00))),
]), THICKNESS)
s3d.hole(body, LEFT_HOLE_RADIUS * 2, on=(LEFT_HOLE_X, 0))
s3d.hole(body, RIGHT_HOLE_RADIUS * 2, on=(RIGHT_HOLE_X, 0))