import sand3d as s3d

HALF_SIDE = 27.94
SIDE_LENGTH = 2 * HALF_SIDE
BASE_HEIGHT = 16.764
POST_RADIUS = 3.937
POST_HEIGHT = 20.32

base = s3d.box("Base", SIDE_LENGTH, SIDE_LENGTH, BASE_HEIGHT)
post = s3d.at(s3d.cylinder("Post", 2 * POST_RADIUS, POST_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, post)
