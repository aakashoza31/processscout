import sand3d as s3d

BASE_RADIUS = 25.4
BASE_HEIGHT = 50.8
POST_DEPTH = 25.4
POST_X_MIN = -8.06
POST_X_MAX = 10.94
POST_Y_MIN = -11.8
POST_Y_MAX = 10.94

base = s3d.cylinder("Part", BASE_RADIUS * 2, BASE_HEIGHT)
post = s3d.at(s3d.box("post", POST_X_MAX - POST_X_MIN, POST_Y_MAX - POST_Y_MIN, POST_DEPTH), x=(POST_X_MIN + POST_X_MAX) / 2, y=(POST_Y_MIN + POST_Y_MAX) / 2, z=BASE_HEIGHT)
s3d.join(base, post)