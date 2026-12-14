import sand3d as s3d

BODY_LENGTH = 18.0
BODY_WIDTH = 3.5
BODY_HEIGHT = 10.0
NOTCH_WIDTH = 8.0
NOTCH_DEPTH = 2.5
SMALL_HOLE_RADIUS = 0.5
LARGE_HOLE_RADIUS = 1.0
SMALL_HOLE_X = -7.5
LARGE_HOLE_X = 7.5
HOLE_Z = 1.5

body = s3d.box("body", BODY_LENGTH, BODY_WIDTH, BODY_HEIGHT)
notch = s3d.at(s3d.box("notch", NOTCH_WIDTH, NOTCH_DEPTH, BODY_HEIGHT + 2.0), y=-BODY_WIDTH / 2 + NOTCH_DEPTH / 2, z=-1.0)
s3d.cut(body, notch)
s3d.hole(body, SMALL_HOLE_RADIUS * 2, on=s3d.local(body, SMALL_HOLE_X, 0, HOLE_Z, 90, 0, 0))
s3d.hole(body, LARGE_HOLE_RADIUS * 2, on=s3d.local(body, LARGE_HOLE_X, 0, HOLE_Z, 90, 0, 0))