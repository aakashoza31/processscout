import sand3d as s3d

BASE_LENGTH = 70.0
BASE_WIDTH = 70.0
BASE_THICKNESS = 6.0
BASE_FILLET = 1.0
CROSS_ARM_LENGTH = 50.0
CROSS_ARM_WIDTH = 12.0
CROSS_HEIGHT = 8.0
CROSS_FILLET = 0.8
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 15.0
CHAMFER_SIZE = 0.6

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=BASE_FILLET), BASE_THICKNESS)
arm_end = CROSS_ARM_LENGTH / 2
arm_half = CROSS_ARM_WIDTH / 2
cross_profile = s3d.poly([(-arm_half, -arm_end), (arm_half, -arm_end), (arm_half, -arm_half), (arm_end, -arm_half), (arm_end, arm_half), (arm_half, arm_half), (arm_half, arm_end), (-arm_half, arm_end), (-arm_half, arm_half), (-arm_end, arm_half), (-arm_end, -arm_half), (-arm_half, -arm_half)], fillet=CROSS_FILLET)
cross = s3d.at(s3d.extrude("Cross", cross_profile, CROSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, cross)
s3d.hole(base, HOLE_DIAMETER, on=[(HOLE_OFFSET, 0), (-HOLE_OFFSET, 0), (0, HOLE_OFFSET), (0, -HOLE_OFFSET)])