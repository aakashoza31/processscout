import sand3d as s3d

BASE_X_MIN = -69.13
BASE_X_MAX = 69.53
BASE_Y_MIN = -62.95
BASE_Y_MAX = 62.25
LEFT_WALL_X_MAX = -65.93
RIGHT_WALL_X_MIN = 63.11
RIGHT_WALL_X_MAX = 67.87
RIGHT_WALL_Y_MIN = -60.89
RIGHT_WALL_Y_MAX = 62.63
BASE_THICKNESS = 3.175
WALL_HEIGHT = 63.5

base_x_size = BASE_X_MAX - BASE_X_MIN
base_y_size = BASE_Y_MAX - BASE_Y_MIN
base_x_center = (BASE_X_MIN + BASE_X_MAX) / 2
base_y_center = (BASE_Y_MIN + BASE_Y_MAX) / 2
left_wall_x_size = LEFT_WALL_X_MAX - BASE_X_MIN
left_wall_x_center = (LEFT_WALL_X_MAX + BASE_X_MIN) / 2 - base_x_center
right_wall_x_size = RIGHT_WALL_X_MAX - RIGHT_WALL_X_MIN
right_wall_x_center = (RIGHT_WALL_X_MAX + RIGHT_WALL_X_MIN) / 2 - base_x_center
right_wall_y_size = RIGHT_WALL_Y_MAX - RIGHT_WALL_Y_MIN
right_wall_y_center = (RIGHT_WALL_Y_MAX + RIGHT_WALL_Y_MIN) / 2 - base_y_center

base = s3d.box("Mesh", base_x_size, base_y_size, BASE_THICKNESS)
left_wall = s3d.at(s3d.box("LeftWall", left_wall_x_size, base_y_size, WALL_HEIGHT), x=left_wall_x_center, y=-base_y_center, z=BASE_THICKNESS)
right_wall = s3d.at(s3d.box("RightWall", right_wall_x_size, right_wall_y_size, WALL_HEIGHT), x=right_wall_x_center, y=right_wall_y_center, z=BASE_THICKNESS)
s3d.join(base, left_wall, right_wall)