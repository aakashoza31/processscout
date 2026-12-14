import sand3d as s3d

HALF_WIDTH = 50.8
HALF_HEIGHT = 36.9
BODY_WIDTH = 2.0 * HALF_WIDTH
BODY_HEIGHT = 2.0 * HALF_HEIGHT
EXTRUSION_DEPTH = 101.6
FRONT_OFFSET = 25.4
STEP_X = 25.4
STEP_Y = 14.04
LOWER_STEP_Y = -17.71
FIRST_CUT_DEPTH = 25.4
SECOND_CUT_DEPTH = 38.1

body = s3d.box("Parametric stepped solid", BODY_WIDTH, BODY_HEIGHT, EXTRUSION_DEPTH)
first_cut = s3d.at(s3d.box("Upper left recess", HALF_WIDTH, HALF_HEIGHT - STEP_Y, FIRST_CUT_DEPTH), x=-HALF_WIDTH / 2.0, y=(STEP_Y + HALF_HEIGHT) / 2.0, z=EXTRUSION_DEPTH - FIRST_CUT_DEPTH)
body = s3d.cut(body, first_cut)
second_cut = s3d.at(s3d.box("Central lower recess", STEP_X, STEP_Y - LOWER_STEP_Y, SECOND_CUT_DEPTH), x=STEP_X / 2.0, y=(LOWER_STEP_Y + STEP_Y) / 2.0, z=EXTRUSION_DEPTH - SECOND_CUT_DEPTH)
body = s3d.cut(body, second_cut)