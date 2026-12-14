import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_THICKNESS = 15.0
SEAT_DIAMETER = 30.0
SEAT_DEPTH = 8.0
HOLE_OFFSET = 20.0
M6_HOLE_DIAMETER = 5.5
CHAMFER_SIZE = 1.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 3.0

HOLE_X_SPACING = BLOCK_LENGTH - 2 * HOLE_OFFSET
HOLE_Y_SPACING = BLOCK_WIDTH - 2 * HOLE_OFFSET

plate = s3d.box("Plate", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_THICKNESS)
s3d.hole(plate, SEAT_DIAMETER, depth=SEAT_DEPTH, on=plate.face("top"))
s3d.hole(plate, M6_HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_X_SPACING, HOLE_Y_SPACING))

long_rib = s3d.at(s3d.box("Long rib", HOLE_X_SPACING, RIB_THICKNESS, RIB_HEIGHT), z=BLOCK_THICKNESS)
s3d.join(plate, long_rib)
cross_rib = s3d.at(s3d.box("Cross rib", RIB_THICKNESS, HOLE_Y_SPACING, RIB_HEIGHT), z=BLOCK_THICKNESS + RIB_HEIGHT)
s3d.chamfer(cross_rib, CHAMFER_SIZE, edges="top")
s3d.join(plate, cross_rib)