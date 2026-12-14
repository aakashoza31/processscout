import sand3d as s3d

PLATE_SIZE = 80
PLATE_THICKNESS = 5
RIB_WIDTH = 15
ARM_WIDTH = 10
ARM_LENGTH = (PLATE_SIZE - RIB_WIDTH) / 2
RIB_EXTRA = 2
HOLE_DIAMETER = 5
HOLE_SPACING = 20
HOLES_X = 4
HOLES_Y = 4
CHAMFER_DIST = 0.5

plate = s3d.extrude("cross plate", s3d.rect(RIB_WIDTH + 2 * ARM_LENGTH, ARM_WIDTH), PLATE_THICKNESS)
vertical_arm = s3d.extrude("vertical arm", s3d.rect(ARM_WIDTH, RIB_WIDTH + 2 * ARM_LENGTH), PLATE_THICKNESS)
s3d.join(plate, vertical_arm)
rib = s3d.at(s3d.extrude("central rib", s3d.rect(RIB_WIDTH, RIB_WIDTH), RIB_EXTRA), z=PLATE_THICKNESS)
s3d.join(plate, rib)
s3d.chamfer(plate, CHAMFER_DIST, edges="side")