import sand3d as s3d
import math

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
GROOVE_WIDTH = 12.0
GROOVE_DEPTH = 6.0
HOLE_DIAMETER = 5.0
COUNTERBORE_DIAMETER = 8.0
COUNTERBORE_DEPTH = 3.0
MOUNTING_HOLE_DIA = 4.0
MOUNTING_HOLE_OFFSET = 10.0
CHAMFER_SIZE = 0.5
RELIEF_HOLE_DIA = 3.0
RELIEF_SPACING = 15.0

arm = s3d.box("arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
s3d.chamfer(arm, CHAMFER_SIZE, edges="all", angle=45)
mount_x = ARM_LENGTH / 2 - MOUNTING_HOLE_OFFSET
s3d.hole(arm, MOUNTING_HOLE_DIA, on=[(-mount_x, 0), (mount_x, 0)])
s3d.hole(arm, HOLE_DIAMETER, on=(0, 0))
s3d.hole(arm, HOLE_DIAMETER, on=(0, 0), cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
relief_count = math.floor(ARM_LENGTH / RELIEF_SPACING) - 1
s3d.hole(arm, RELIEF_HOLE_DIA, on=s3d.grid(relief_count, 1, RELIEF_SPACING).move(x=-ARM_LENGTH / 2 + RELIEF_SPACING))
groove_profile = s3d.poly([(-GROOVE_WIDTH / 2, ARM_THICKNESS + CHAMFER_SIZE), (GROOVE_WIDTH / 2, ARM_THICKNESS + CHAMFER_SIZE), (0, ARM_THICKNESS - GROOVE_DEPTH)])
groove = s3d.extrude("groove cutter", groove_profile, ARM_LENGTH, on=s3d.Frame((0, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.cut(arm, groove)