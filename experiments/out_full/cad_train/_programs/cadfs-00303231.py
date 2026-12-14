import sand3d as s3d
OUTER_W = 4000.0
OUTER_D = 3000.0
WALL = 100.0
HEIGHT = 3000.0
LEFT = s3d.at(s3d.box("left_wall", WALL, OUTER_D, HEIGHT), x=-OUTER_W / 2 + WALL / 2)
RIGHT = s3d.at(s3d.box("right_wall", WALL, OUTER_D, HEIGHT), x=OUTER_W / 2 - WALL / 2)
BACK = s3d.at(s3d.box("back_wall", OUTER_W - 2 * WALL, WALL, HEIGHT), y=OUTER_D / 2 - WALL / 2)
FRONT_LEFT_W = 2650.0
FRONT_RIGHT_W = 600.0
FRONT_LEFT = s3d.at(s3d.box("front_left_wall", FRONT_LEFT_W, WALL, HEIGHT), x=-OUTER_W / 2 + FRONT_LEFT_W / 2, y=-OUTER_D / 2 + WALL / 2)
FRONT_RIGHT = s3d.at(s3d.box("front_right_wall", FRONT_RIGHT_W, WALL, HEIGHT), x=OUTER_W / 2 - FRONT_RIGHT_W / 2, y=-OUTER_D / 2 + WALL / 2)
ENCLOSURE = s3d.join(LEFT, RIGHT, BACK, FRONT_LEFT, FRONT_RIGHT)