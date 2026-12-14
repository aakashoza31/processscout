import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 30.0
RIB_HEIGHT = 40.0
RIB_EXTRA_THICKNESS = 3.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 30.0
HOLE_OFFSET_Y = 0.0
CHAMFER_DIM = 0.8

plate = s3d.extrude("BasePlate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH), PLATE_THICKNESS)
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_EXTRA_THICKNESS), y=-PLATE_LENGTH / 4, z=PLATE_THICKNESS)
s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING).move(y=-PLATE_LENGTH / 4 + HOLE_OFFSET_Y))
s3d.chamfer(plate, CHAMFER_DIM, edges="all", angle=1.0)