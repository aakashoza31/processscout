import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
CUTOUT_WIDTH = 20.0
CUTOUT_HEIGHT = 6.0
CHAMFER_SIZE = 1.0
PIVOT_DIAMETER = 10.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_OFFSET = 15.0

arm = s3d.extrude("Arm", s3d.rect(ARM_WIDTH, ARM_THICKNESS, chamfer=CHAMFER_SIZE), ARM_LENGTH)
s3d.hole(arm, PIVOT_DIAMETER, on=s3d.Frame((0, 0, ARM_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(arm, MOUNT_HOLE_DIA, on=[s3d.Frame((0, 0, MOUNT_HOLE_OFFSET), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, 0, ARM_LENGTH - MOUNT_HOLE_OFFSET), normal=(1, 0, 0), up=(0, 0, 1))])
cutout = s3d.box("SideCutout", ARM_THICKNESS, CUTOUT_HEIGHT, CUTOUT_WIDTH)
cutout = s3d.at(cutout, x=-ARM_WIDTH / 2 + ARM_THICKNESS / 2, z=ARM_LENGTH / 2)
s3d.cut(arm, cutout)
