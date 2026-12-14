import sand3d as s3d

BASE_RADIUS = 14.5
BASE_TOP_RADIUS = 11.75
BASE_HEIGHT = 2.8
BEVEL_BOTTOM_HEIGHT = 0.5
POST_RADIUS = 4.25
POST_HEIGHT = 18.4
POST_HALF_WIDTH = 2.4
HOLE_RADIUS = 1.2
HOLE_HEIGHT = 15.2

base = s3d.revolve("Base", [(0, 0), (BASE_RADIUS, 0), (BASE_TOP_RADIUS, BEVEL_BOTTOM_HEIGHT), (BASE_TOP_RADIUS, BASE_HEIGHT), (0, BASE_HEIGHT)])
post = s3d.cylinder("Post", POST_RADIUS * 2, POST_HEIGHT - BASE_HEIGHT)
post = s3d.at(post, z=BASE_HEIGHT)
trim = s3d.box("Post flats", POST_HALF_WIDTH * 2, POST_RADIUS * 4, POST_HEIGHT - BASE_HEIGHT + 2)
trim = s3d.at(trim, z=BASE_HEIGHT - 1)
post = s3d.intersect(post, trim)
s3d.join(base, post)
hole_tool = s3d.cylinder("Hole cutter", HOLE_RADIUS * 2, POST_RADIUS * 4)
hole_tool = s3d.at(hole_tool, x=-POST_RADIUS * 2, z=HOLE_HEIGHT, ry=90)
s3d.cut(base, hole_tool)