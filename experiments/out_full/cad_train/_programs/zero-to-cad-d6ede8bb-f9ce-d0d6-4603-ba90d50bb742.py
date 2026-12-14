import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 80.0
PLATE_THICKNESS = 8.0
RIB_WIDTH = 30.0
RIB_HEIGHT = 2.0
SLOT_LENGTH = 60.0
SLOT_WIDTH = 6.0
HOLE_DIAMETER = 5.0
HOLE_RING_RADIUS = 30.0
NUM_HOLE = 5
CHAMFER_SIZE = 0.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THICKNESS, on=plate.face("top"))
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THICKNESS, on=plate.face("top").turn(rz=90))
s3d.hole(plate, HOLE_DIAMETER, depth=PLATE_THICKNESS, on=s3d.ring(NUM_HOLE, HOLE_RING_RADIUS))