import sand3d as s3d

FLOOR_WIDTH = 558
FLOOR_DEPTH = 552
FLOOR_THICKNESS = 6
SIDE_WALL_THICKNESS = 12
SIDE_WALL_HEIGHT = 200
SIDE_WALL_DEPTH = 552
BACK_WIDTH = 624
BACK_HEIGHT = 480
BACK_THICKNESS = 20

floor = s3d.box("floor", FLOOR_WIDTH, FLOOR_DEPTH, FLOOR_THICKNESS)
floor = s3d.at(floor, y=-BACK_THICKNESS / 2, z=BACK_HEIGHT / 2 - 195)
left_wall = s3d.box("left_wall", SIDE_WALL_THICKNESS, SIDE_WALL_DEPTH, SIDE_WALL_HEIGHT)
left_wall = s3d.at(left_wall, x=-(FLOOR_WIDTH / 2 + SIDE_WALL_THICKNESS / 2), y=-BACK_THICKNESS / 2, z=BACK_HEIGHT / 10)
right_wall = s3d.copy(left_wall)
right_wall = s3d.at(right_wall, x=FLOOR_WIDTH / 2 + SIDE_WALL_THICKNESS / 2)
back_wall = s3d.box("back_wall", BACK_WIDTH, BACK_THICKNESS, BACK_HEIGHT)
back_wall = s3d.at(back_wall, y=FLOOR_DEPTH / 2, z=0)
solid = s3d.join(floor, left_wall, right_wall, back_wall)