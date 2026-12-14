import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
PAD_DIAMETER = 30.0
PAD_HEIGHT = 4.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 3.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 4.0
HOLE_OFFSET_X = 25.0
HOLE_OFFSET_Y = 15.0
CHAMFER_DISTANCE = 0.8

plate = s3d.extrude("BasePlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
s3d.hole(plate, PAD_DIAMETER, depth=PLATE_THICKNESS)
pad = s3d.at(s3d.cylinder("CentralPad", PAD_DIAMETER, PAD_HEIGHT), z=0)
s3d.join(plate, pad)
rib = s3d.box("PeripheralRib", PLATE_LENGTH - 2 * RIB_WIDTH, PLATE_WIDTH - 2 * RIB_WIDTH, RIB_HEIGHT)
s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))