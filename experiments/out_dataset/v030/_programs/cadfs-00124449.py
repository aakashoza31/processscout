import sand3d as s3d

OUTER_DIAMETER = 25.4
WALL_THICKNESS = 2.54
TUBE_HEIGHT = 63.83
FRONT_X_MIN = -22.141
FRONT_X_MAX = 18.81
FRONT_Z_MIN = 10.35
FRONT_Z_MAX = 55.01
FRONT_CUT_DEPTH = 29.8618
RIGHT_Y_MIN = -17.54
RIGHT_Y_MAX = 25.48
RIGHT_Z_MIN = 5.17
RIGHT_Z_MAX = 59.98
RIGHT_CUT_DEPTH = 45.42

body = s3d.cylinder("tube", OUTER_DIAMETER, TUBE_HEIGHT)
inner = s3d.at(s3d.cylinder("interior", OUTER_DIAMETER - 2 * WALL_THICKNESS, TUBE_HEIGHT - WALL_THICKNESS), z=0)
body = s3d.cut(body, inner)
front = s3d.at(s3d.box("front opening tool", FRONT_X_MAX - FRONT_X_MIN, FRONT_CUT_DEPTH, FRONT_Z_MAX - FRONT_Z_MIN), x=(FRONT_X_MIN + FRONT_X_MAX) / 2, y=FRONT_CUT_DEPTH / 2, z=FRONT_Z_MIN)
body = s3d.cut(body, front)
right = s3d.at(s3d.box("right opening tool", RIGHT_CUT_DEPTH, RIGHT_Y_MAX - RIGHT_Y_MIN, RIGHT_Z_MAX - RIGHT_Z_MIN), x=RIGHT_CUT_DEPTH / 2, y=(RIGHT_Y_MIN + RIGHT_Y_MAX) / 2, z=RIGHT_Z_MIN)
body = s3d.cut(body, right)