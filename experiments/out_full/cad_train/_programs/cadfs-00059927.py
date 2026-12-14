import sand3d as s3d

HALF_WIDTH = 50.0
BASE_Y_FRONT = -5.0
BASE_Y_BACK = 0.0
BASE_HEIGHT = 10.0
UPPER_Y_BACK = 33.1
UPPER_HEIGHT = 2.0
POST_Y = 29.6
POST_RADIUS = 1.5
POST_HEIGHT = 10.0

base = s3d.box("ParametricSolid", 2 * HALF_WIDTH, BASE_Y_BACK - BASE_Y_FRONT, BASE_HEIGHT)
base = s3d.at(base, y=(BASE_Y_FRONT + BASE_Y_BACK) / 2)
upper = s3d.box("upper", 2 * HALF_WIDTH, UPPER_Y_BACK - BASE_Y_FRONT, UPPER_HEIGHT)
upper = s3d.at(upper, y=(BASE_Y_FRONT + UPPER_Y_BACK) / 2)
base = s3d.join(base, upper)
post = s3d.cylinder("post", 2 * POST_RADIUS, POST_HEIGHT)
post = s3d.at(post, y=POST_Y)
base = s3d.join(base, post)