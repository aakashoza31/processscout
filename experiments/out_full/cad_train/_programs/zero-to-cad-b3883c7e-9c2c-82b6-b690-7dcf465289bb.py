import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_THICKNESS = 5.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 10.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 3.5
HOLE_ROWS = 2
HOLE_COLUMNS = 3
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0
RIB_SPACING = 12.0
CHAMFER_DISTANCE = 0.8

plate = s3d.box("Plate", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
slot = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BLOCK_THICKNESS + 2 * BLOCK_THICKNESS)
s3d.cut(plate, slot)
rib_count_x = int((BLOCK_LENGTH - 2 * RIB_SPACING) // RIB_SPACING)
rib_offset = -BLOCK_LENGTH / 2 + (rib_count_x + 1) * RIB_SPACING / 2
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, BLOCK_WIDTH - 2 * RIB_SPACING, RIB_HEIGHT), on=s3d.grid(rib_count_x, 1, RIB_SPACING).move(x=rib_offset), z=BLOCK_THICKNESS)
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="bottom")
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")