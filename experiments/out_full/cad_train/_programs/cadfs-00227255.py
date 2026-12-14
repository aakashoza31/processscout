import sand3d as s3d

CENTER_RADIUS = 87.5
TIP_RADIUS = 285.0
ARM_START_RADIUS = 72.0
ARM_END_RADIUS = 285.0
ARM_ROOT_HALF_WIDTH = 15.0
ARM_TIP_HALF_WIDTH = 27.0
PLATE_THICKNESS = 1 / 101.6
PATTERN_COUNT = 6
SLOT_INNER_RADIUS = 101.0
SLOT_OUTER_RADIUS = 270.0
SLOT_HALF_WIDTH = 3.175
SLOT_OFFSET = 10.5

base = s3d.cylinder("Parametric six arm plate", 2 * CENTER_RADIUS, PLATE_THICKNESS)
arm_profile = s3d.poly([
    (ARM_START_RADIUS, ARM_ROOT_HALF_WIDTH),
    (107.4, 20.8), (142.9, 24.4), (178.4, 26.5),
    (213.9, 27.9), (249.4, 29.0), (285.0, ARM_TIP_HALF_WIDTH),
    (285.0, -ARM_TIP_HALF_WIDTH), (249.4, -29.0),
    (213.9, -27.9), (178.4, -26.5), (142.9, -24.4),
    (107.4, -20.8), (ARM_START_RADIUS, -ARM_ROOT_HALF_WIDTH),
])
arm = s3d.extrude("arm", arm_profile, PLATE_THICKNESS)
s3d.join(base, s3d.at(arm, on=s3d.ring(PATTERN_COUNT, 0)))
slot_profile = s3d.mirror(s3d.poly([
    (SLOT_INNER_RADIUS, SLOT_OFFSET - SLOT_HALF_WIDTH),
    (SLOT_OUTER_RADIUS, SLOT_OFFSET - SLOT_HALF_WIDTH * 0.72),
    (SLOT_OUTER_RADIUS, SLOT_OFFSET + SLOT_HALF_WIDTH * 0.72),
    (SLOT_INNER_RADIUS, SLOT_OFFSET + SLOT_HALF_WIDTH),
]), flip="y")
slot_tool = s3d.extrude("slot cutter", slot_profile, PLATE_THICKNESS * 3)
s3d.cut(base, s3d.at(slot_tool, z=-PLATE_THICKNESS, on=s3d.ring(PATTERN_COUNT, 0)))