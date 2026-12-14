import sand3d as s3d
OUTER_DIAMETER = 25.4
BODY_LENGTH = 241.3
BODY_OFFSET = 25.4
HOLE_DIAMETER = 2 * 2.5527
HOLE_DEPTH = 15.24
SEGMENT_COUNT = 96
body = s3d.at(s3d.cylinder("Body", OUTER_DIAMETER, BODY_LENGTH), ry=90, x=-BODY_LENGTH / 2, z=OUTER_DIAMETER / 2)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((-BODY_LENGTH / 2, 0, OUTER_DIAMETER / 2), normal=(-1, 0, 0)))
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((BODY_LENGTH / 2, 0, OUTER_DIAMETER / 2), normal=(1, 0, 0)))