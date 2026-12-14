import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 40.0
PLATE_THICKNESS = 5.0
CENTRAL_CUTOUT = 20.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
HOLE_DIAMETER = 3.2
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 25.0
HOLE_ROWS = 2
HOLE_COLS = 5
EDGE_CHAMFER = 0.5

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
s3d.cut(plate, s3d.extrude("central square cutter", s3d.rect(CENTRAL_CUTOUT, CENTRAL_CUTOUT), PLATE_THICKNESS + 2 * (PLATE_THICKNESS + 2 * EDGE_CHAMFER), both=True))
slot_middle = s3d.extrude("slot middle cutter", s3d.rect(PLATE_THICKNESS + 2 * EDGE_CHAMFER + PLATE_THICKNESS, SLOT_LENGTH - SLOT_WIDTH), SLOT_WIDTH, both=True)
s3d.cut(plate, slot_middle)
s3d.hole(plate, SLOT_WIDTH, on=[(0, -(SLOT_LENGTH - SLOT_WIDTH) / 2), (0, (SLOT_LENGTH - SLOT_WIDTH) / 2)])
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))