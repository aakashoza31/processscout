import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 6.0
CENTRAL_HOLE_DIAMETER = 30.0
RIB_WIDTH = 8.0
RIB_LENGTH = 50.0
RIB_HEIGHT = 2.0
RIB_SPACING = 20.0
CHAMFER_SIZE = 1.0

plate = s3d.extrude("BasePlate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE)
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(3, 1, RIB_SPACING), z=PLATE_THICKNESS)
s3d.join(plate, ribs)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)