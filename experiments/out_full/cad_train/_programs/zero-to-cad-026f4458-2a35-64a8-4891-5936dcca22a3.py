import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
PAD_SIZE = 30.0
PAD_HEIGHT = 4.0
PAD_CHAMFER = 1.0
THROUGH_HOLE_DIA = 10.0
CORNER_HOLE_DIA = 6.0
CORNER_HOLE_OFFSET = 12.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = 4.0
EDGE_CHAMFER = 0.5

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
# Slot enters from the +Y edge, centred through plate thickness and width.
slot = s3d.box("slot", SLOT_LENGTH, SLOT_DEPTH, SLOT_WIDTH)
s3d.cut(plate, s3d.at(slot, y=PLATE_WIDTH / 2 - SLOT_DEPTH / 2, z=PLATE_THICKNESS / 2 - SLOT_WIDTH / 2))
pad = s3d.box("pad", PAD_SIZE, PAD_SIZE, PAD_HEIGHT)
pad = s3d.at(pad, y=PLATE_WIDTH / 2, z=PLATE_THICKNESS)
s3d.chamfer(pad, PAD_CHAMFER, edges="top")
s3d.join(plate, pad)
s3d.hole(plate, THROUGH_HOLE_DIA, on=(0, PLATE_WIDTH / 2))
s3d.hole(plate, CORNER_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * CORNER_HOLE_OFFSET, PLATE_WIDTH - 2 * CORNER_HOLE_OFFSET))
s3d.chamfer(plate, EDGE_CHAMFER, edges="side", angle=45)
