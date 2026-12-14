import sand3d as s3d
HALF_LENGTH = 33.0
SHOULDER_X = 13.0
TOP_Y = 4.0
BODY_DEPTH = 35.0
LARGE_HOLE_RADIUS = 2.75
SMALL_HOLE_RADIUS = 1.075
SMALL_HOLE_OFFSET = 8.5
NOTCH_WIDTH = 3.0
NOTCH_DEPTH = 7.3
body = s3d.extrude("Body", s3d.poly([(-HALF_LENGTH, 0), (-SHOULDER_X, TOP_Y), (SHOULDER_X, TOP_Y), (HALF_LENGTH, 0), (SHOULDER_X, -TOP_Y), (-SHOULDER_X, -TOP_Y)]), BODY_DEPTH)
s3d.hole(body, 2 * LARGE_HOLE_RADIUS)
s3d.hole(body, 2 * SMALL_HOLE_RADIUS, on=[s3d.Frame((-SMALL_HOLE_OFFSET, 0, 0)), s3d.Frame((SMALL_HOLE_OFFSET, 0, 0))])
notches = s3d.box("Notch", NOTCH_WIDTH, 2 * HALF_LENGTH, NOTCH_DEPTH)
notches = s3d.at(notches, on=[s3d.Frame((-SHOULDER_X, 0, 0)), s3d.Frame((SHOULDER_X, 0, 0))])
s3d.cut(body, notches)