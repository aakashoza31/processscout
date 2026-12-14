import sand3d as s3d

PLATE_LENGTH = 80
PLATE_WIDTH = 50
PLATE_THICKNESS = 5
RIB_HEIGHT = 10
RIB_BASE = 30
RIB_THICKNESS = 3
HOLE_DIAMETER = 5
HOLE_SPACING_X = 30
HOLE_SPACING_Y = 15
CHAMFER_SIZE = 1

plate = s3d.extrude("BasePlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
plate = s3d.at(plate, x=-RIB_THICKNESS / 2, y=-RIB_BASE / 2 + PLATE_WIDTH / 2 - 25)
s3d.chamfer(plate, CHAMFER_SIZE, edges="all")
rib = s3d.extrude("Rib", s3d.poly([(0, 0), (RIB_BASE, 0), (0, RIB_HEIGHT)]), RIB_THICKNESS)
rib = s3d.at(rib, x=PLATE_LENGTH / 2 - RIB_THICKNESS / 2, y=-RIB_BASE / 2, rx=90, rz=90)
s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-RIB_THICKNESS / 2))