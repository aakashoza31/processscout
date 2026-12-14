import sand3d as s3d

ARM_LENGTH = 80.0
ARM_HEIGHT = 30.0
ARM_THICKNESS = 10.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 5.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 12.0

arm = s3d.extrude("Arm", s3d.poly([(-ARM_HEIGHT / 2, -ARM_THICKNESS / 2), (ARM_HEIGHT / 2, -ARM_THICKNESS / 2), (ARM_HEIGHT / 2, ARM_THICKNESS / 2), (RIB_WIDTH / 2, ARM_THICKNESS / 2), (RIB_WIDTH / 2, ARM_THICKNESS / 2 + RIB_HEIGHT), (-RIB_WIDTH / 2, ARM_THICKNESS / 2 + RIB_HEIGHT), (-RIB_WIDTH / 2, ARM_THICKNESS / 2), (-ARM_HEIGHT / 2, ARM_THICKNESS / 2)]), 2 * ARM_LENGTH, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(arm, HOLE_DIAMETER, depth=2 * ARM_LENGTH, on=[s3d.Frame((-ARM_LENGTH, -HOLE_SPACING / 2, 0), normal=(-1, 0, 0), up=(0, 0, 1)), s3d.Frame((-ARM_LENGTH, HOLE_SPACING / 2, 0), normal=(-1, 0, 0), up=(0, 0, 1))])
s3d.transform(arm, z=ARM_THICKNESS / 2)
