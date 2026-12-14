import sand3d as s3d

BODY_RADIUS = 12.5
BODY_FLAT_X = -8.5
BODY_HEIGHT = 18.0
PAD_HALF_WIDTH = 7.5
PAD_CORNER_RADIUS = 3.0
PAD_HEIGHT = 2.0
CROSS_HOLE_DIAMETER = 8.5
TOP_HOLE_DIAMETER = 6.8
TOP_HOLE_DEPTH = 10.0

body = s3d.at(s3d.cylinder("Body", BODY_RADIUS * 2, BODY_HEIGHT), x=-2)
trim = s3d.at(s3d.box("Trim", BODY_RADIUS * 4, BODY_RADIUS * 4, BODY_HEIGHT * 2), x=BODY_FLAT_X - 2 + BODY_RADIUS * 2, z=0)
s3d.intersect(body, trim)
pad = s3d.at(s3d.extrude("Pad", s3d.rect(PAD_HALF_WIDTH * 2, PAD_HALF_WIDTH * 2, r=PAD_CORNER_RADIUS), PAD_HEIGHT), x=-2, z=BODY_HEIGHT)
s3d.join(body, pad)
s3d.hole(body, CROSS_HOLE_DIAMETER, on=s3d.Frame((BODY_FLAT_X - 2, 0, BODY_HEIGHT / 2), normal=(-1, 0, 0)))
s3d.hole(body, TOP_HOLE_DIAMETER, depth=TOP_HOLE_DEPTH, on=s3d.Frame((-2, 0, BODY_HEIGHT + PAD_HEIGHT)))