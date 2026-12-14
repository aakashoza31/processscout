import sand3d as s3d

SIDE_LENGTH = 127.0
HOLE_DIAMETER = 76.2
HOLE_DEPTH = 25.4

part = s3d.box("Part", SIDE_LENGTH, SIDE_LENGTH, SIDE_LENGTH)
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((0, -SIDE_LENGTH / 2, SIDE_LENGTH / 2), (0, -1, 0)))
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((SIDE_LENGTH / 2, 0, SIDE_LENGTH / 2), (1, 0, 0)))
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((0, 0, SIDE_LENGTH), (0, 0, 1)))