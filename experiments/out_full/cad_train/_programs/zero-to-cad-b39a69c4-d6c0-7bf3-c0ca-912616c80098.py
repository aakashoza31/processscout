import sand3d as s3d

PULLEY_DIAMETER = 80.0
PULLEY_THICKNESS = 15.0
HUB_RADIUS_STEP1 = 20.0
HUB_RADIUS_STEP2 = 15.0
STEP_HEIGHT1 = 5.0
STEP_HEIGHT2 = 5.0
CHAMFER_DISTANCE = 0.5
TOOTH_COUNT = 12
TOOTH_HEIGHT = 5.0
TOOTH_WIDTH = 4.0
KEYWAY_WIDTH = 5.0
KEYWAY_DEPTH = HUB_RADIUS_STEP2 - 2.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 30.0

pulley = s3d.cylinder("Pulley", PULLEY_DIAMETER, PULLEY_THICKNESS)
s3d.chamfer(pulley, CHAMFER_DISTANCE, edges=("top", "bottom"), angle=45)
tooth_array_radius = PULLEY_DIAMETER / 2 - TOOTH_HEIGHT / 2
relief = s3d.box("Tooth relief", TOOTH_WIDTH, TOOTH_HEIGHT, PULLEY_THICKNESS + 2 * CHAMFER_DISTANCE + 2.0)
relief = s3d.at(relief, on=s3d.ring(TOOTH_COUNT, tooth_array_radius))
s3d.cut(pulley, relief)
keyway = s3d.box("Keyway", KEYWAY_WIDTH, KEYWAY_DEPTH, PULLEY_THICKNESS + 2 * CHAMFER_DISTANCE + 2.0)
s3d.cut(pulley, keyway)
s3d.hole(pulley, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING), depth=PULLEY_THICKNESS)