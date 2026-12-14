import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
POCKET_WIDTH = 12.0
POCKET_HEIGHT = 6.0
POCKET_DEPTH = 4.0
PIN_DIAMETER = 4.0
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIA = 5.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0

arm = s3d.extrude("arm", s3d.poly([(0, 0), (ARM_LENGTH, 0), (ARM_LENGTH, ARM_WIDTH / 2), (ARM_LENGTH / 2, ARM_WIDTH / 2), (ARM_LENGTH / 2, ARM_WIDTH), (0, ARM_WIDTH)]), ARM_THICKNESS)
arm = s3d.at(arm, x=-ARM_LENGTH / 2, y=-ARM_WIDTH / 2)
s3d.hole(arm, MOUNT_HOLE_DIA, depth=ARM_THICKNESS + CHAMFER_SIZE, on=s3d.grid(2, 1, ARM_LENGTH / 2).move(y=-ARM_WIDTH / 4, z=ARM_THICKNESS))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, ARM_WIDTH * 0.6, RIB_HEIGHT), x=ARM_LENGTH * 0.4 - ARM_LENGTH / 2, y=-ARM_WIDTH / 2, z=ARM_THICKNESS)
s3d.join(arm, rib)
s3d.chamfer(arm, CHAMFER_SIZE, edges="side")