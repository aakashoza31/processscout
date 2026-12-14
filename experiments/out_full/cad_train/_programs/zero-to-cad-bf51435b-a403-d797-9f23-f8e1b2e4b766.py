import sand3d as s3d
BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
STEP_HEIGHT = 10.0
NUM_STEPS = 5
REDUCTION_FACTOR = 0.8
RELIEF_WIDTH = 20.0
RELIEF_DEPTH = 30.0
RELIEF_OFFSET = 5.0
EDGE_CHAMFER = 1.0
base = s3d.extrude("spacer base", s3d.rect(BASE_LENGTH, BASE_WIDTH), STEP_HEIGHT)
upper = s3d.loft("spacer upper",
    s3d.at(s3d.rect(BASE_LENGTH, BASE_WIDTH), z=STEP_HEIGHT),
    s3d.at(s3d.rect(BASE_LENGTH * REDUCTION_FACTOR, BASE_WIDTH * REDUCTION_FACTOR), z=2 * STEP_HEIGHT),
    s3d.at(s3d.rect(BASE_LENGTH * REDUCTION_FACTOR**2, BASE_WIDTH * REDUCTION_FACTOR**2), z=3 * STEP_HEIGHT),
    s3d.at(s3d.rect(BASE_LENGTH * REDUCTION_FACTOR**3, BASE_WIDTH * REDUCTION_FACTOR**3), z=4 * STEP_HEIGHT),
    s3d.at(s3d.rect(BASE_LENGTH * REDUCTION_FACTOR**4, BASE_WIDTH * REDUCTION_FACTOR**4), z=5 * STEP_HEIGHT))
spacer = s3d.join(base, upper)
relief_height = (NUM_STEPS * STEP_HEIGHT - 2 * RELIEF_OFFSET) + STEP_HEIGHT
cutter = s3d.box("relief cutter", RELIEF_WIDTH, RELIEF_DEPTH, relief_height)
s3d.cut(spacer, cutter)
s3d.chamfer(spacer, EDGE_CHAMFER, edges="side")