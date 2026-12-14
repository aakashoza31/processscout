import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 15.0
WALL_THICKNESS = 5.0
BEARING_DIAMETER = 30.0
BEARING_DEPTH = 10.0
COOLANT_HOLE_DIAMETER = 5.0
COOLANT_HOLE_SPACING_X = 20.0
COOLANT_HOLE_SPACING_Y = 10.0
COOLANT_HOLE_ROWS = 2
COOLANT_HOLE_COLUMNS = 3
RIB_HEIGHT = 3.0
RIB_WIDTH = 8.0
RIB_LENGTH = 30.0
CHAMFER_DISTANCE = 0.8

block = s3d.box("block", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.hole(block, BEARING_DIAMETER, depth=BEARING_DEPTH, on=block.face("top"))
coolant_x_start = -BLOCK_LENGTH / 2 + WALL_THICKNESS + COOLANT_HOLE_SPACING_X / 2
coolant_y_start = -BLOCK_WIDTH / 2 + WALL_THICKNESS + COOLANT_HOLE_SPACING_Y / 2
coolant_frames = s3d.grid(COOLANT_HOLE_COLUMNS, COOLANT_HOLE_ROWS, COOLANT_HOLE_SPACING_X, COOLANT_HOLE_SPACING_Y).move(x=coolant_x_start + (COOLANT_HOLE_COLUMNS - 1) * COOLANT_HOLE_SPACING_X / 2, y=coolant_y_start + (COOLANT_HOLE_ROWS - 1) * COOLANT_HOLE_SPACING_Y / 2)
s3d.hole(block, COOLANT_HOLE_DIAMETER, on=coolant_frames)
rib_offset_y = BLOCK_WIDTH / 2 - WALL_THICKNESS - RIB_WIDTH / 2
rib = s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_WIDTH), RIB_HEIGHT)
ribs = s3d.at(rib, x=0, y=rib_offset_y, z=BLOCK_HEIGHT)
ribs_other = s3d.transform(s3d.copy(ribs), mirror="y")
s3d.join(block, ribs, ribs_other)
s3d.chamfer(block, CHAMFER_DISTANCE, edges="side", angle=30)
