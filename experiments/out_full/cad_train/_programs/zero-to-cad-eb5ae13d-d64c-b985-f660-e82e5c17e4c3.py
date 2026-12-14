import sand3d as s3d
WIDTH = 80.0
DEPTH = 50.0
BASE_THICKNESS = 8.0
STEP_HEIGHT = 12.0
STEP_WIDTH = 60.0
STEP_DEPTH = 30.0
BOSS_RADIUS = 8.0
NOTCH_WIDTH = 30.0
NOTCH_DEPTH = 20.0
CHAMFER = 1.0
base = s3d.box("Parametric stepped plate", WIDTH, DEPTH, BASE_THICKNESS)
step = s3d.at(s3d.box("Step", STEP_WIDTH, STEP_DEPTH, STEP_HEIGHT), z=BASE_THICKNESS)
s3d.chamfer(step, CHAMFER, edges="top", angle=30)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BASE_THICKNESS), z=BASE_THICKNESS + STEP_HEIGHT)
s3d.join(base, step, boss)
notch_center_y = -0.5 * DEPTH + 0.5 * NOTCH_DEPTH
s3d.pocket(base, s3d.rect(NOTCH_WIDTH, NOTCH_DEPTH), depth=BASE_THICKNESS + CHAMFER, on=s3d.Frame((0, notch_center_y, BASE_THICKNESS)))