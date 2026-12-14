import sand3d as s3d

LENGTH = 1315
HEIGHT = 890
DEPTH = 584
WALL = 16
INNER_LENGTH = LENGTH - 2 * WALL
INNER_HEIGHT = HEIGHT - WALL
LOWER_REAR_DEPTH = 100
UPPER_REAR_DEPTH = 150

bottom_wall = s3d.at(s3d.box("bottom_wall", LENGTH, WALL, WALL), y=WALL / 2 - HEIGHT / 2)
top_wall = s3d.at(s3d.box("top_wall", LENGTH, WALL, WALL), y=HEIGHT / 2 - WALL / 2)
left_wall = s3d.at(s3d.box("left_wall", WALL, INNER_HEIGHT, WALL), x=-LENGTH / 2 + WALL / 2)
right_wall = s3d.at(s3d.box("right_wall", WALL, INNER_HEIGHT, WALL), x=LENGTH / 2 - WALL / 2)
left_side = s3d.at(s3d.box("left_side", WALL, HEIGHT, DEPTH), x=-LENGTH / 2 + WALL / 2)
right_side = s3d.at(s3d.box("right_side", WALL, HEIGHT, DEPTH), x=LENGTH / 2 - WALL / 2)
lower_rear_strip = s3d.at(s3d.box("lower_rear_strip", INNER_LENGTH, WALL, LOWER_REAR_DEPTH), y=HEIGHT / 2 - WALL / 2)
upper_rear_strip = s3d.at(s3d.box("upper_rear_strip", INNER_LENGTH, WALL, UPPER_REAR_DEPTH), y=HEIGHT / 2 - WALL / 2, z=DEPTH - UPPER_REAR_DEPTH)
mesh = s3d.join(bottom_wall, top_wall, left_wall, right_wall, left_side, right_side, lower_rear_strip, upper_rear_strip)
