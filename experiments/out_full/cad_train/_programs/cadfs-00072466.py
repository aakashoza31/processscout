import sand3d as s3d

PART_WIDTH = 99.9
PART_HEIGHT = 36.94
DEPTH = 20.06
OPENING_WIDTH = 25.4
OPENING_HEIGHT = 8.51
OPENING_Z_LOW = 5.77

part = s3d.box("Part", PART_WIDTH, PART_HEIGHT, DEPTH)
cutter = s3d.at(s3d.box("ThroughOpening", PART_WIDTH + 2, OPENING_WIDTH, OPENING_HEIGHT), z=OPENING_Z_LOW)
s3d.cut(part, cutter)