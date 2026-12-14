import sand3d as s3d

BASE_LENGTH = 200
BASE_WIDTH = 100
BASE_HEIGHT = 25
POST_RADIUS = 5
POST_HEIGHT = 25

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
posts = s3d.at(s3d.cylinder("Post", 2 * POST_RADIUS, POST_HEIGHT), on=[s3d.Frame((x, 0, BASE_HEIGHT)) for x in [-50, -32, -12, 10, 34, 60]])
s3d.join(base, posts)