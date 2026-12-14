import sand3d as s3d

BASE_WIDTH = 36.81 - 15.06
BASE_DEPTH = -8.22 - (-19.22)
BASE_THICKNESS = 1.0
WALL_THICKNESS = 1.0
WALL_HEIGHT = 7.4
POST_RADIUS = 1.2
POST_HEIGHT = 5.0

floor = s3d.box("floor", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
left_wall = s3d.at(s3d.box("left wall", WALL_THICKNESS, BASE_DEPTH, WALL_HEIGHT), x=-BASE_WIDTH / 2 + WALL_THICKNESS / 2)
right_wall = s3d.at(s3d.box("right wall", WALL_THICKNESS, BASE_DEPTH, WALL_HEIGHT), x=BASE_WIDTH / 2 - WALL_THICKNESS / 2)
posts = s3d.at(s3d.cylinder("posts", POST_RADIUS * 2, POST_HEIGHT), on=s3d.grid(2, 1, 9.5), x=-1.125, y=-2.3)
s3d.join(floor, left_wall, right_wall, posts)