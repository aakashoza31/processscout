import sand3d as s3d

BASE_WIDTH = 4.0
TRIANGLE_HEIGHT = 2.31
PART_LENGTH = 28.0
HOLE_DIAMETER = 3.2
HOLE_END_OFFSET = 3.044

part = s3d.extrude("Part", s3d.poly([(0, 0), (BASE_WIDTH, 0), (0, TRIANGLE_HEIGHT)]), PART_LENGTH)
part = s3d.at(part, x=-BASE_WIDTH / 2, y=-TRIANGLE_HEIGHT / 2)
s3d.hole(part, HOLE_DIAMETER, depth=TRIANGLE_HEIGHT + 4, on=[s3d.Frame((0, 0, HOLE_END_OFFSET), normal=(0, -1, 0)), s3d.Frame((0, 0, PART_LENGTH - HOLE_END_OFFSET), normal=(0, -1, 0))])