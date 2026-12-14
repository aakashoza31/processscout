import sand3d as s3d

TOTAL_WIDTH = 76.38
FIRST_STEP_X = 52.51
SECOND_STEP_X = 30.36
STEP_HEIGHT = 22.72
PROFILE_HEIGHT = 3 * STEP_HEIGHT
DEPTH = 48.768

profile = s3d.poly([
    (0, 0),
    (-TOTAL_WIDTH, 0),
    (-TOTAL_WIDTH, STEP_HEIGHT),
    (-FIRST_STEP_X, STEP_HEIGHT),
    (-FIRST_STEP_X, 2 * STEP_HEIGHT),
    (-SECOND_STEP_X, 2 * STEP_HEIGHT),
    (-SECOND_STEP_X, PROFILE_HEIGHT),
    (0, PROFILE_HEIGHT),
])
stepped_extrusion = s3d.extrude("SteppedExtrusion", profile, DEPTH)