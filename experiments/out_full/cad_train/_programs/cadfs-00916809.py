import sand3d as s3d

OUTER_RADIUS = 6.5
BODY_LENGTH = 13.0
AXIAL_HOLE_RADIUS = 1.75
AXIAL_HOLE_DEPTH = 6.0
SIDE_HOLE_RADIUS = 1.5
SIDE_HOLE_DEPTH = 7.0
SIDE_HOLE_AXIAL_OFFSET = -3.21
NOTCH_HALF_WIDTH = 0.25
NOTCH_BOTTOM = 2.62
NOTCH_TOP = 6.5
NOTCH_DEPTH = 1.0

body = s3d.at(s3d.cylinder("ParametricBody", 2 * OUTER_RADIUS, BODY_LENGTH), ry=90, x=-BODY_LENGTH / 2)
s3d.hole(body, 2 * AXIAL_HOLE_RADIUS, depth=AXIAL_HOLE_DEPTH, on=s3d.Frame((-BODY_LENGTH / 2, 0, 0), normal=(1, 0, 0)))
notch_height = NOTCH_TOP - NOTCH_BOTTOM
notch = s3d.box("notch", NOTCH_DEPTH, 2 * NOTCH_HALF_WIDTH, notch_height)
notch = s3d.at(notch, x=BODY_LENGTH / 2 - NOTCH_DEPTH / 2, y=0, z=(NOTCH_BOTTOM + NOTCH_TOP) / 2)
s3d.cut(body, notch)
s3d.hole(body, 2 * SIDE_HOLE_RADIUS, depth=SIDE_HOLE_DEPTH, on=s3d.Frame((SIDE_HOLE_AXIAL_OFFSET, OUTER_RADIUS, 0), normal=(0, 1, 0)))