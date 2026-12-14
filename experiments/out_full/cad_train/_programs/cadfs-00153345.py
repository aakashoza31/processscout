import sand3d as s3d

OUTER_WIDTH = 205.0
OUTER_LENGTH = 285.0
BASE_THICKNESS = 3.0
WALL_THICKNESS = 3.0
WALL_HEIGHT = 50.0
DIVIDER_Y = 40.0

part = s3d.box("base", OUTER_WIDTH, OUTER_LENGTH, BASE_THICKNESS)
walls = s3d.box("walls", WALL_THICKNESS, OUTER_LENGTH, WALL_HEIGHT)
s3d.at(walls, x=-OUTER_WIDTH / 2 + WALL_THICKNESS / 2, z=BASE_THICKNESS)
right_wall = s3d.copy(walls)
s3d.at(right_wall, x=OUTER_WIDTH / 2 - WALL_THICKNESS / 2, z=BASE_THICKNESS)
front_wall = s3d.box("front wall", OUTER_WIDTH, WALL_THICKNESS, WALL_HEIGHT)
s3d.at(front_wall, y=-OUTER_LENGTH / 2 + WALL_THICKNESS / 2, z=BASE_THICKNESS)
back_wall = s3d.copy(front_wall)
s3d.at(back_wall, y=OUTER_LENGTH / 2 - WALL_THICKNESS / 2, z=BASE_THICKNESS)
divider = s3d.box("divider", OUTER_WIDTH - 2 * WALL_THICKNESS, WALL_THICKNESS, WALL_HEIGHT)
s3d.at(divider, y=DIVIDER_Y, z=BASE_THICKNESS)
s3d.join(part, walls, right_wall, front_wall, back_wall, divider)