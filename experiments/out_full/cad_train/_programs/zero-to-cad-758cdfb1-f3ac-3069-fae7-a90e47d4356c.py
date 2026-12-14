import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 5.0
EDGE_CLEARANCE = 5.0
HOLE_DIAMETER = 1.05
HOLE_ROWS = 4
HOLE_COLS = 3
CHAMFER_DIST = 0.3
FILLET_RAD = 0.2
SLOT_WIDTH = 5.0
SLOT_SPACING = 10.0
RIB_EXTRA = 1.5
RIB_SIZE = 12.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 3.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
hole_spacing_x = (PLATE_LENGTH - 2 * EDGE_CLEARANCE - HOLE_DIAMETER) / (HOLE_COLS - 1)
hole_spacing_y = (PLATE_WIDTH - 2 * EDGE_CLEARANCE - HOLE_DIAMETER) / (HOLE_ROWS - 1)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, hole_spacing_x, hole_spacing_y).move(x=-PLATE_LENGTH / 2 + EDGE_CLEARANCE, y=-PLATE_WIDTH / 2 + EDGE_CLEARANCE))
slot_length = PLATE_LENGTH - 2 * EDGE_CLEARANCE - 2 * CORNER_RADIUS
slots = s3d.extrude("Slot cutter", s3d.rect(slot_length, SLOT_WIDTH), PLATE_THICKNESS + 2)
s3d.cut(plate, s3d.at(slots, x=0, y=-SLOT_SPACING, z=-1), s3d.at(s3d.copy(slots), x=0, y=0, z=-1), s3d.at(s3d.copy(slots), x=0, y=SLOT_SPACING, z=-1))
s3d.soften(plate, FILLET_RAD, angle=30)