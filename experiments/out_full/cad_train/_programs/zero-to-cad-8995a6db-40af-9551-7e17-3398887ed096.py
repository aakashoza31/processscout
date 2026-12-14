import sand3d as s3d

BASE_RADIUS = 10
BASE_HEIGHT = 5
POST_WIDTH = 2
POST_DEPTH = 2
POST_HEIGHT = 5
CORNER_RADIUS = 0.5

base = s3d.cylinder("Base", BASE_RADIUS * 2, BASE_HEIGHT)
post = s3d.extrude("RoundedPost", s3d.rect(POST_WIDTH, POST_DEPTH, r=CORNER_RADIUS), POST_HEIGHT)
s3d.at(post, z=BASE_HEIGHT)
s3d.join(base, post)