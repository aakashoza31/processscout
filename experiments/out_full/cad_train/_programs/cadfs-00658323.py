import sand3d as s3d

WIDTH = 58.0
DEPTH = 59.4
HEIGHT = 54.0
WALL = 4.0

bottom = s3d.box("bottom", WIDTH, DEPTH, WALL)
left_wall = s3d.at(s3d.box("left_wall", WALL, DEPTH, HEIGHT), x=-WIDTH / 2 + WALL / 2, y=0, z=0)
right_wall = s3d.at(s3d.box("right_wall", WALL, DEPTH, HEIGHT), x=WIDTH / 2 - WALL / 2, y=0, z=0)
front_wall = s3d.at(s3d.box("front_wall", WIDTH, WALL, HEIGHT), x=0, y=-DEPTH / 2 + WALL / 2, z=0)
s3d.join(bottom, left_wall, right_wall, front_wall)
s3d.transform(bottom, z=0)