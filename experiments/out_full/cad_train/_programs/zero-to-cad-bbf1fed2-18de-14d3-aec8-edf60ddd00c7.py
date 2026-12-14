import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 30.0
BASE_THICKNESS = 5.0
RIB_WIDTH = 4.0
RIB_THICKNESS = 2.0
RIB_SPACING = 10.0
RIB_COUNT = 5
ARM_LENGTH = 40.0
ARM_WIDTH = 12.0
ARM_THICKNESS = 2.0
SNAP_RIDGE_HEIGHT = 1.5
SNAP_RIDGE_WIDTH = 6.0
VENT_SLOT_WIDTH = 1.0
VENT_SLOT_LENGTH = 6.0
VENT_COUNT = 3
OVERLAP = 0.3
SNAP_STEP_LENGTH = 2.0

base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, BASE_THICKNESS + OVERLAP), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING))
s3d.join(base, ribs)
arm_start_x = -BASE_WIDTH / 2
arm_start_y = -BASE_DEPTH / 2
arm_start_z = BASE_THICKNESS - OVERLAP
arm_profile = s3d.poly([
    (arm_start_x, arm_start_z),
    (arm_start_x + ARM_LENGTH, arm_start_z),
    (arm_start_x + ARM_LENGTH, arm_start_z + ARM_THICKNESS),
    (arm_start_x + ARM_LENGTH - SNAP_RIDGE_WIDTH, arm_start_z + ARM_THICKNESS),
    (arm_start_x + ARM_LENGTH - SNAP_RIDGE_WIDTH, arm_start_z + ARM_THICKNESS + SNAP_RIDGE_HEIGHT),
    (arm_start_x + ARM_LENGTH - SNAP_RIDGE_WIDTH - SNAP_STEP_LENGTH, arm_start_z + ARM_THICKNESS + SNAP_RIDGE_HEIGHT),
    (arm_start_x + ARM_LENGTH - SNAP_RIDGE_WIDTH - SNAP_STEP_LENGTH, arm_start_z + ARM_THICKNESS),
    (arm_start_x, arm_start_z + ARM_THICKNESS),
])
arm = s3d.extrude("arm", arm_profile, ARM_WIDTH)
arm = s3d.at(arm, y=arm_start_y + ARM_WIDTH, rx=90)
s3d.join(base, arm)
vent_spacing = (ARM_LENGTH - VENT_SLOT_WIDTH) / (VENT_COUNT - 1)
slots = s3d.at(s3d.box("vent", VENT_SLOT_WIDTH, ARM_WIDTH + OVERLAP, VENT_SLOT_LENGTH), on=s3d.grid(VENT_COUNT, 1, vent_spacing))
slots = s3d.at(slots, x=arm_start_x - ARM_LENGTH / 2 + VENT_SLOT_WIDTH / 2, y=arm_start_y + ARM_WIDTH / 2, z=arm_start_z + ARM_THICKNESS / 2 - VENT_SLOT_LENGTH / 2)
s3d.cut(base, slots)