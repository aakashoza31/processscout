import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 12.0
MOUNT_NOTCH_WIDTH = 20.0
MOUNT_NOTCH_DEPTH = 6.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 30.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0
HOLE_COUNT = 5
CHAMFER_SIZE = 1.0

plate = s3d.box("Part", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
s3d.at(plate, y=-ARM_LENGTH / 2 + RIB_WIDTH / 2, z=0)
notch = s3d.box("Notch cutter", MOUNT_NOTCH_WIDTH, MOUNT_NOTCH_DEPTH, ARM_THICKNESS + 1)
s3d.at(notch, x=-ARM_LENGTH / 2 + MOUNT_NOTCH_WIDTH / 2, y=-ARM_LENGTH / 2 + RIB_WIDTH / 2, z=0)
s3d.cut(plate, notch)
rib = s3d.box("Rib", RIB_WIDTH, ARM_LENGTH, RIB_HEIGHT)
s3d.at(rib, y=ARM_WIDTH / 2 - RIB_WIDTH / 2 - ARM_LENGTH / 2 + RIB_WIDTH / 2, z=0)
s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING, 0).move(x=-ARM_LENGTH / 2 + HOLE_SPACING, y=ARM_WIDTH / 2 - RIB_WIDTH / 2 - ARM_LENGTH / 2 + RIB_WIDTH / 2), depth=max(ARM_THICKNESS, RIB_HEIGHT) + 2 * CHAMFER_SIZE)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")