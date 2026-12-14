import sand3d as s3d

PART_LENGTH = 160
PART_HEIGHT = 78
PART_DEPTH = 20
CUT_DEPTH = 25
CUT_WIDTH = 8
CUT_HEIGHT = 4

part = s3d.box("Part", PART_LENGTH, PART_HEIGHT, PART_DEPTH)
cutter = s3d.at(s3d.box("Cutout", CUT_DEPTH, CUT_HEIGHT, CUT_WIDTH), x=PART_LENGTH / 2 - CUT_DEPTH / 2, y=-PART_HEIGHT / 2 + CUT_HEIGHT / 2)
s3d.cut(part, cutter)