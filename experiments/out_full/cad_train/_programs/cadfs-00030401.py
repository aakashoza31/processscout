import sand3d as s3d

POST_HALF_WIDTH = 44.45
CAP_HALF_WIDTH = 63.5
POST_DEPTH = 1047.75
CAP_HEIGHT = 69.85

post = s3d.box("SteppedSquarePost", 2 * POST_HALF_WIDTH, 2 * POST_HALF_WIDTH, POST_DEPTH)
cap = s3d.at(s3d.box("Cap", 2 * CAP_HALF_WIDTH, 2 * CAP_HALF_WIDTH, CAP_HEIGHT), z=POST_DEPTH)
s3d.join(post, cap)