import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
BASE_THICKNESS = 5.0
STEP_WIDTH = 40.0
STEP_HEIGHT = 8.0
CLEARANCE_HOLE_DIAMETER = 5.0
CLEARANCE_HOLE_MARGIN = 8.0
CHAMFER_SIZE = 1.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 3.0
POCKET_MARGIN = 10.0
POCKET_DEPTH = BASE_THICKNESS / 2

base = s3d.box("Result", PLATE_WIDTH, PLATE_HEIGHT, BASE_THICKNESS)
step_profile = s3d.poly([
    (-STEP_WIDTH / 2 + CHAMFER_SIZE, -STEP_WIDTH / 2),
    (STEP_WIDTH / 2 - CHAMFER_SIZE, -STEP_WIDTH / 2),
    (STEP_WIDTH / 2, -STEP_WIDTH / 2 + CHAMFER_SIZE),
    (STEP_WIDTH / 2, STEP_WIDTH / 2 - CHAMFER_SIZE),
    (STEP_WIDTH / 2 - CHAMFER_SIZE, STEP_WIDTH / 2),
    (-STEP_WIDTH / 2 + CHAMFER_SIZE, STEP_WIDTH / 2),
    (-STEP_WIDTH / 2, STEP_WIDTH / 2 - CHAMFER_SIZE),
    (-STEP_WIDTH / 2, -STEP_WIDTH / 2 + CHAMFER_SIZE),
])
step = s3d.extrude("Step", step_profile, STEP_HEIGHT)
step = s3d.at(step, z=BASE_THICKNESS)
s3d.join(base, step)

hole_offset = STEP_WIDTH / 2 - CLEARANCE_HOLE_MARGIN
s3d.hole(base, CLEARANCE_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * hole_offset, 2 * hole_offset))

boss = s3d.cylinder("CentralBoss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
boss = s3d.at(boss, z=BASE_THICKNESS + STEP_HEIGHT)
s3d.join(base, boss)