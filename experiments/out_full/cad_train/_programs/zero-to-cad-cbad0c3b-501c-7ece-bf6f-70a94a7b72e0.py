import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 30.0
BASE_THICKNESS = 5.0
STEP_HEIGHT = 15.0
ARM_TOP_WIDTH = 20.0
ARM_THICKNESS = 5.0
CHAMFER_DIST = 1.0
MOUNT_HOLE_DIAMETER = 5.0
RIB_WIDTH = 5.0
RIB_SPACING = 12.0

base = s3d.box("Clamp bracket", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="side", angle=45)
rib_length = BASE_LENGTH - 10.0
rib_height = BASE_THICKNESS + 2.0
num_ribs = int((BASE_WIDTH - RIB_WIDTH) // RIB_SPACING)
ribs = [s3d.at(s3d.box("rib", rib_length, RIB_WIDTH, rib_height), y=-BASE_WIDTH / 2.0 + RIB_WIDTH / 2.0 + i * RIB_SPACING) for i in range(num_ribs)]
s3d.join(base, ribs)
arm = s3d.loft("arm",
    s3d.at(s3d.rect(BASE_LENGTH * 0.6, BASE_THICKNESS), z=0),
    s3d.at(s3d.rect(BASE_LENGTH * 0.5, BASE_THICKNESS * 0.9), z=STEP_HEIGHT),
    s3d.at(s3d.rect(BASE_LENGTH * 0.4, BASE_THICKNESS * 0.8), z=STEP_HEIGHT + STEP_HEIGHT * 2.0),
    s3d.at(s3d.rect(ARM_TOP_WIDTH, ARM_THICKNESS), z=STEP_HEIGHT + STEP_HEIGHT * 2.0 + STEP_HEIGHT * 3.0))
s3d.join(base, arm)
s3d.hole(base, MOUNT_HOLE_DIAMETER)
