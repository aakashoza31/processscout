import sand3d as s3d
BASE_RADIUS = 47.93
BASE_HEIGHT = 25.4
POST_WIDTH = 12.7
POST_HEIGHT = 25.4
FILLET_RADIUS = 5.08
base = s3d.cylinder("Base", BASE_RADIUS * 2, BASE_HEIGHT)
post = s3d.at(s3d.box("Post", POST_WIDTH, POST_WIDTH, POST_HEIGHT), x=POST_WIDTH / 2, y=-POST_WIDTH / 2, z=BASE_HEIGHT)
s3d.join(base, post)
s3d.fillet(base, FILLET_RADIUS, edges="top")