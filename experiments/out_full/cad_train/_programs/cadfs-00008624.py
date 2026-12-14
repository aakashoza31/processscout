import sand3d as s3d

BASE_HALF_WIDTH = 6.5
BASE_HALF_LENGTH = 6.0
BASE_RADIUS = BASE_HALF_LENGTH
BASE_HEIGHT = 3.0
BASE_FILLET = 1.0
POST_RADIUS = 2.8
POST_HEIGHT = 15.0
POST_FILLET = 1.0
LEFT_POST_X = -5.41
RIGHT_POST_X = 5.93
POST_Y = 0.0
RELIEF_WIDTH = 0.5
RELIEF_LENGTH = 6.0
RELIEF_DEPTH = 10.0
RELIEF_X = LEFT_POST_X
RELIEF_Z = BASE_HEIGHT + POST_HEIGHT - RELIEF_DEPTH / 2.0

base = s3d.extrude("base", s3d.slot(2 * BASE_HALF_WIDTH + 2 * BASE_RADIUS, 2 * BASE_RADIUS), BASE_HEIGHT)
left_post = s3d.at(s3d.cylinder("left post", 2 * POST_RADIUS, POST_HEIGHT), x=LEFT_POST_X, y=POST_Y, z=BASE_HEIGHT)
s3d.fillet(left_post, POST_FILLET, edges="top bottom")
right_post = s3d.at(s3d.cylinder("right post", 2 * POST_RADIUS, POST_HEIGHT), x=RIGHT_POST_X, y=POST_Y, z=BASE_HEIGHT)
s3d.fillet(right_post, POST_FILLET, edges="top bottom")
s3d.join(base, left_post, right_post)
relief = s3d.at(s3d.box("relief", RELIEF_WIDTH, RELIEF_LENGTH, RELIEF_DEPTH), x=RELIEF_X, y=POST_Y, z=RELIEF_Z - RELIEF_DEPTH / 2)
s3d.cut(base, relief)