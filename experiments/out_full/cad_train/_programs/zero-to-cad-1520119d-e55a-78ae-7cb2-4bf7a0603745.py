import sand3d as s3d

BASE_WIDTH = 80.0
BASE_HEIGHT = 20.0
BASE_THICK = 6.0
STEP_WIDTH = 50.0
STEP_HEIGHT = 10.0
STEP_THICK = 4.0
HOLE_DIAMETER = 12.0
POCKET_DEPTH = 4.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 8.0
TAB_THICK = 4.0
CHAMFER_SIZE = 1.0
REAR_OFFSET = 5.0

step_y = (BASE_HEIGHT - STEP_HEIGHT) / 2
pocket_y = step_y + STEP_HEIGHT / 2
offset_x = BASE_WIDTH / 2 - TAB_WIDTH / 2 - REAR_OFFSET
spacing_y = BASE_HEIGHT / 4

base = s3d.box("Base", BASE_WIDTH, BASE_HEIGHT, BASE_THICK)
tabs = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICK), on=s3d.grid(1, 3, 0, spacing_y).move(x=-offset_x), z=0)
s3d.join(base, tabs)
step = s3d.box("Step", STEP_WIDTH, STEP_HEIGHT, STEP_THICK)
step = s3d.at(step, y=step_y, z=BASE_THICK)
s3d.chamfer(step, CHAMFER_SIZE, edges="top")
s3d.join(base, step)
s3d.hole(base, HOLE_DIAMETER, depth=POCKET_DEPTH, on=s3d.Frame((0, pocket_y, BASE_THICK + STEP_THICK)).offset(-POCKET_DEPTH))