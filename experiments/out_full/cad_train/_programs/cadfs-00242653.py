import sand3d as s3d

PART_WIDTH = 13.6
PART_HEIGHT = 4.9
PART_DEPTH = 8
HOLE_DIAMETER = 3
HOLE_DEPTH = 5

part = s3d.box("Part", PART_WIDTH, PART_HEIGHT, PART_DEPTH)
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=part.face("top"))