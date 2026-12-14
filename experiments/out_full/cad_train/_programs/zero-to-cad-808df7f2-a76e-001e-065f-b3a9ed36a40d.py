import sand3d as s3d

BRACKET_LENGTH = 80
BRACKET_WIDTH = 40
BRACKET_THICKNESS = 8
GUIDE_SLOT_LENGTH = 60
GUIDE_SLOT_WIDTH = 12
GUIDE_SLOT_DEPTH = 4
THROUGH_HOLE_DIAMETER = 10
LATTICE_CELL_SIZE = 6
LATTICE_ROD_RADIUS = 1
FILLET_RADIUS = 2

plate = s3d.at(s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS), z=GUIDE_SLOT_DEPTH)
s3d.hole(plate, THROUGH_HOLE_DIAMETER)
slot_tool = s3d.at(s3d.extrude("slot tool", s3d.rect(GUIDE_SLOT_LENGTH, GUIDE_SLOT_WIDTH), BRACKET_THICKNESS), z=GUIDE_SLOT_DEPTH)
s3d.cut(plate, slot_tool)
longitudinal = s3d.at(s3d.box("longitudinal bars", LATTICE_ROD_RADIUS * 2, GUIDE_SLOT_WIDTH - 2 * LATTICE_ROD_RADIUS, GUIDE_SLOT_DEPTH), on=s3d.grid(10, 1, LATTICE_CELL_SIZE), z=0)
transverse = s3d.at(s3d.box("transverse bars", GUIDE_SLOT_LENGTH - 2 * LATTICE_ROD_RADIUS, LATTICE_ROD_RADIUS * 2, GUIDE_SLOT_DEPTH), on=s3d.grid(1, 2, 0, LATTICE_CELL_SIZE), z=0)
lattice = s3d.join(longitudinal[0], *longitudinal[1:], *transverse)
