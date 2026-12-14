import sand3d as s3d

BLOCK_LENGTH = 70.0
BLOCK_WIDTH = 50.0
BLOCK_THICKNESS = 15.0
THROUGH_HOLE_DIAMETER = 20.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 6.0
SLOT_MARGIN = 8.0
SLOT_COUNT = 3
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 3.0
CORNER_PADDING = 12.0
CBORE_RADIUS = 2.5
CBORE_OUTER_RADIUS = 5.0
CBORE_DEPTH = 3.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 15.0

plate = s3d.box("Plate", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="bottom")
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.hole(plate, THROUGH_HOLE_DIAMETER)
slot_spacing = (BLOCK_WIDTH - 2 * SLOT_MARGIN - SLOT_COUNT * SLOT_WIDTH) / (SLOT_COUNT - 1)
slot_pitch = SLOT_WIDTH + slot_spacing
slots = s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), BLOCK_THICKNESS + 2)
s3d.cut(plate, s3d.at(slots, on=s3d.grid(1, SLOT_COUNT, 0, slot_pitch)))
corner_x = (BLOCK_LENGTH - CORNER_PADDING) / 2
corner_y = (BLOCK_WIDTH - CORNER_PADDING) / 2
corners = s3d.grid(2, 2, 2 * corner_x, 2 * corner_y)
s3d.hole(plate, 2 * CBORE_RADIUS, on=corners, cbore=(2 * CBORE_OUTER_RADIUS, CBORE_DEPTH))
rib = s3d.box("Bottom rib", RIB_WIDTH, BLOCK_LENGTH, RIB_HEIGHT)
s3d.join(plate, rib)