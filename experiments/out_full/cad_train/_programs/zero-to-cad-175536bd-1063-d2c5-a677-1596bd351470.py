import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
SHELL_THICKNESS = 1.0
PAD_DIAMETER = 30.0
PAD_HEIGHT = 6.0
HOLE_DIAMETER = 4.5
HOLE_CIRCLE_RADIUS = 25.0
NUM_HOLES = 8
EDGE_CHAMFER = 1.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_OFFSET = 10.0
SLOT_DEPTH = 2.0
SLOT_WIDTH = 20.0
SLOT_LENGTH = 40.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER, edges="top")
pad = s3d.cylinder("pad", PAD_DIAMETER, PAD_HEIGHT)
s3d.join(plate, pad)
rib_x = PLATE_LENGTH / 2 - RIB_OFFSET - RIB_THICKNESS / 2
rib_length = PLATE_WIDTH - 2 * RIB_OFFSET
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, rib_length, RIB_HEIGHT), on=s3d.grid(2, 1, 2 * rib_x))
s3d.join(plate, ribs)
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=SLOT_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(NUM_HOLES, HOLE_CIRCLE_RADIUS))