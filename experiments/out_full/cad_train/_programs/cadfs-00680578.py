import sand3d as s3d

BASE_WIDTH = 10
BASE_DEPTH = BASE_WIDTH
BASE_HEIGHT = 10
POST_RADIUS = 4
POST_HEIGHT = 15

base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
post = s3d.at(s3d.cylinder("Post", POST_RADIUS * 2, POST_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, post)