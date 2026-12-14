import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 40.0
BASE_THICKNESS = 6.0
BASE_CORNER_FILLET = 4.0
ARM_LENGTH = 70.0
ARM_MAX_WIDTH = 12.0
ARM_MIN_WIDTH = 6.0
ARM_THICKNESS = 6.0
NOTCH_WIDTH = 3.0
NOTCH_DEPTH = 2.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 8.0
SLOT_SPACING = 12.0
NUM_SLOTS = 4
CHAMFER_DIST = 1.5

base = s3d.at(s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=BASE_CORNER_FILLET), BASE_THICKNESS), x=-ARM_LENGTH / 2)
arm_start_x = BASE_WIDTH / 2 - ARM_LENGTH / 2
arm_end_x = arm_start_x + ARM_LENGTH
half_max = ARM_MAX_WIDTH / 2
half_min = ARM_MIN_WIDTH / 2
chamfer_y = half_min - CHAMFER_DIST
arm = s3d.extrude("Arm", s3d.poly([
    (arm_start_x, -half_max),
    (arm_end_x - CHAMFER_DIST, -chamfer_y),
    (arm_end_x, -chamfer_y),
    (arm_end_x, chamfer_y),
    (arm_end_x - CHAMFER_DIST, half_min),
    (arm_start_x, half_max),
]), ARM_THICKNESS)
arm = s3d.at(arm, z=BASE_THICKNESS / 2)
notch_center_x = BASE_WIDTH / 2 + ARM_LENGTH / 2 - ARM_LENGTH / 2
notch_tool = s3d.at(s3d.extrude("Notch cutter", s3d.rect(NOTCH_WIDTH, NOTCH_DEPTH), BASE_THICKNESS + ARM_THICKNESS / 2), x=notch_center_x)
s3d.cut(arm, notch_tool)
slot_pitch = SLOT_WIDTH + SLOT_SPACING
slot_pattern_center_x = ARM_LENGTH / 2
slot_tool = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), BASE_THICKNESS + ARM_THICKNESS / 2)
slots = s3d.at(slot_tool, on=s3d.grid(NUM_SLOTS, 1, slot_pitch).move(x=slot_pattern_center_x))
s3d.cut(arm, slots)