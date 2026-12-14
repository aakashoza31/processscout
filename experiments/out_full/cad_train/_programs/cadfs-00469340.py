import sand3d as s3d
BODY_DEPTH = 15.0
HOLE_DIAMETER = 8.5
COUNTERSINK_DIAMETER = 22.4
COUNTERSINK_ANGLE = 90.0
SKETCH_CENTER_Y = 0.48
# Octagon profile points in millimetres, recentered from the source sketch coordinates.
PROFILE = [(12.69, 4.69), (12.29, -5.65), (4.69, -12.69), (-5.65, -12.29), (-12.69, -4.69), (-12.29, 5.65), (-4.69, 12.69), (5.65, 12.29)]
body = s3d.extrude("OctagonalBody", s3d.poly(PROFILE), BODY_DEPTH)
s3d.hole(body, HOLE_DIAMETER, on=(0, 0), csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))