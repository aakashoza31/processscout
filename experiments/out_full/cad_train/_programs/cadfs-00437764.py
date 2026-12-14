import sand3d as s3d

OUTER_WIDTH = 25.4
OUTER_HEIGHT = 457.2
HOLE_DIAMETER = 6.35
HOLE_CENTER_SPACING = 425.45
THICKNESS = 25.4
CUT_OVERHANG = 1

part = s3d.box("Part", OUTER_WIDTH, OUTER_HEIGHT, THICKNESS)
cutter = s3d.extrude("Capsule cutter", s3d.slot(HOLE_CENTER_SPACING + HOLE_DIAMETER, HOLE_DIAMETER), THICKNESS + 2 * CUT_OVERHANG)
cutter = s3d.at(cutter, rz=90, z=-CUT_OVERHANG)
s3d.cut(part, cutter)
