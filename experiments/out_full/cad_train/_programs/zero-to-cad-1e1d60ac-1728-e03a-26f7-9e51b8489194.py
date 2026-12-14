import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
CENTRAL_HOLE_DIAMETER = 15.0
COUNTERSINK_HOLE_DIAMETER = 6.0
COUNTERSINK_ANGLE = 82.0
COUNTERSINK_DEPTH = 4.0
EDGE_MARGIN = 10.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 10.0
CHAMFER_SIZE = 0.5

plate = s3d.box("BasePlate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
rib_y = PLATE_WIDTH / 2 - RIB_THICKNESS / 2
rib = s3d.at(s3d.box("Rib", PLATE_LENGTH, RIB_THICKNESS, RIB_HEIGHT), y=rib_y, z=PLATE_THICKNESS)
rib_other = s3d.transform(s3d.copy(rib), mirror="y")
s3d.join(plate, rib, rib_other)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
hole_x = PLATE_LENGTH / 2 - EDGE_MARGIN
hole_y = PLATE_WIDTH / 2 - EDGE_MARGIN
s3d.hole(plate, COUNTERSINK_HOLE_DIAMETER, on=[(-hole_x, -hole_y), (-hole_x, hole_y), (hole_x, -hole_y), (hole_x, hole_y)], csk=(COUNTERSINK_HOLE_DIAMETER + COUNTERSINK_DEPTH, COUNTERSINK_ANGLE))
s3d.chamfer(plate, CHAMFER_SIZE, angle=25.0)