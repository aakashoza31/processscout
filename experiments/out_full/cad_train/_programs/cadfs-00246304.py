import sand3d as s3d

PART_WIDTH = 152.4
PART_DEPTH = 86.36
PART_HEIGHT = 152.4
ENGRAVING_DEPTH = 5.0
TEXT_SIZE = 25.0
TEXT_EXTRUSION = ENGRAVING_DEPTH + 0.2

part = s3d.box("Part", PART_WIDTH, PART_DEPTH, PART_HEIGHT)
cutter = s3d.extrude("EngravingCutter", s3d.text("5HP\nLOAD", TEXT_SIZE), TEXT_EXTRUSION)
cutter = s3d.at(cutter, z=PART_HEIGHT - ENGRAVING_DEPTH)
s3d.cut(part, cutter)