import sand3d as s3d

BASE_RADIUS = 15.26
UPPER_RADIUS = 12.56
POST_RADIUS = 1.27
BASE_DEPTH = 2
UPPER_DEPTH = 7
POST_DEPTH = 2

base = s3d.cylinder("base", BASE_RADIUS * 2, BASE_DEPTH)
upper = s3d.at(s3d.cylinder("upper", UPPER_RADIUS * 2, UPPER_DEPTH - BASE_DEPTH), z=BASE_DEPTH)
post = s3d.at(s3d.cylinder("post", POST_RADIUS * 2, POST_DEPTH), z=UPPER_DEPTH)
s3d.join(base, upper, post)