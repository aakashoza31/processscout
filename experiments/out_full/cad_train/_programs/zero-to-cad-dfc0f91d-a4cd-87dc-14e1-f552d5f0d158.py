import sand3d as s3d

BLOCK_LENGTH = 60.0
BLOCK_WIDTH = 45.0
BLOCK_THICKNESS = 15.0
CENTRAL_HOLE_DIAMETER = 20.0
CORNER_PADDING = 12.0
CBORE_RADIUS = 2.5
CBORE_OUTER_RADIUS = 5.0
CBORE_DEPTH = 3.0
FILLET_RADIUS = 1.0
SLOT_LENGTH = 50.0
SLOT_WIDTH = 8.0
SLOT_ANGLE = 45.0

plate = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
corner_x = (BLOCK_LENGTH - CORNER_PADDING) / 2
corner_y = (BLOCK_WIDTH - CORNER_PADDING) / 2
s3d.hole(plate, CBORE_RADIUS, cbore=(CBORE_OUTER_RADIUS, CBORE_DEPTH), on=s3d.grid(2, 2, 2 * corner_x, 2 * corner_y))
slot_height = BLOCK_THICKNESS + 2 * FILLET_RADIUS
slot = s3d.extrude("slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), slot_height)
s3d.cut(plate, s3d.at(slot, z=-FILLET_RADIUS, rz=SLOT_ANGLE), s3d.at(s3d.copy(slot), z=-FILLET_RADIUS, rz=-SLOT_ANGLE))
s3d.fillet(plate, FILLET_RADIUS, edges="top")