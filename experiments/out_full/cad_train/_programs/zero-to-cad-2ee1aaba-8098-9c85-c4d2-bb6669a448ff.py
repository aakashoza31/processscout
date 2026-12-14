import sand3d as s3d

PLATE_THICKNESS = 5.0
ARM_WIDTH = 20.0
ARM_LENGTH = 40.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 15.0
EDGE_CHAMFER = 1.0
MOUNT_HOLE_DIAMETER = 12.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 2.0
RIB_SPACING = 20.0

plate = s3d.join(
    s3d.box("vertical arm", ARM_WIDTH, ARM_LENGTH * 2, PLATE_THICKNESS),
    s3d.box("horizontal arm", ARM_LENGTH * 2, ARM_WIDTH, PLATE_THICKNESS),
)
plate = s3d.at(plate, z=RIB_HEIGHT)
s3d.chamfer(plate, EDGE_CHAMFER)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(4, ARM_WIDTH / 2 + HOLE_SPACING / 2).move(z=RIB_HEIGHT + PLATE_THICKNESS / 2))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(4, ARM_LENGTH - HOLE_SPACING / 2).move(z=RIB_HEIGHT + PLATE_THICKNESS / 2))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, ARM_LENGTH).move(z=RIB_HEIGHT + PLATE_THICKNESS / 2))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING), z=0)
s3d.join(plate, ribs)