import sand3d as s3d

X_MIN = -163.58
X_MAX = 166.62
Y_MIN = -67.21
Y_MAX = 186.79
LEFT_STEP_WIDTH = 38.1
LOWER_STEP_HEIGHT = 38.1
THICKNESS = 2.54

WIDTH = X_MAX - X_MIN
HEIGHT = Y_MAX - Y_MIN
STEP_X = -WIDTH / 2 + LEFT_STEP_WIDTH
STEP_Y = -HEIGHT / 2 + LOWER_STEP_HEIGHT
base = s3d.extrude("Part", s3d.rect(WIDTH, HEIGHT), THICKNESS)
raised = s3d.extrude("Raised strips", s3d.poly([(-WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, STEP_Y), (STEP_X, STEP_Y), (STEP_X, HEIGHT / 2), (-WIDTH / 2, HEIGHT / 2)]), THICKNESS)
s3d.at(raised, z=THICKNESS)
s3d.join(base, raised)