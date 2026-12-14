import sand3d as s3d

OUTER_HALF_WIDTH = 38.0
FRONT_Y = -38.0
REAR_Y = 63.0
BASE_THICKNESS = 2.0
WALL_HEIGHT = 16.0
SIDE_WALL_THICKNESS = OUTER_HALF_WIDTH - 36.5
DIVIDER_WIDTH = 2.0
DIVIDER_END = 36.5

outer_width = 2.0 * OUTER_HALF_WIDTH
outer_length = REAR_Y - FRONT_Y
wall_z_center = BASE_THICKNESS + WALL_HEIGHT / 2.0
outer_x_center = OUTER_HALF_WIDTH - SIDE_WALL_THICKNESS / 2.0
front_back_y_center = (FRONT_Y + REAR_Y) / 2.0 - front_back_shift if False else (FRONT_Y + REAR_Y) / 2.0 - (FRONT_Y + REAR_Y) / 2.0
front_back_wall_length = outer_width - 2.0 * SIDE_WALL_THICKNESS

base = s3d.box("Base", outer_width, outer_length, BASE_THICKNESS)
left = s3d.at(s3d.box("LeftWall", SIDE_WALL_THICKNESS, outer_length, WALL_HEIGHT + BASE_THICKNESS), x=-outer_x_center, y=0, z=BASE_THICKNESS)
right = s3d.at(s3d.box("RightWall", SIDE_WALL_THICKNESS, outer_length, WALL_HEIGHT + BASE_THICKNESS), x=outer_x_center, y=0, z=BASE_THICKNESS)
front = s3d.at(s3d.box("FrontWall", front_back_wall_length, SIDE_WALL_THICKNESS, WALL_HEIGHT + BASE_THICKNESS), y=FRONT_Y + SIDE_WALL_THICKNESS / 2.0 - (FRONT_Y + REAR_Y) / 2.0, z=BASE_THICKNESS)
rear = s3d.at(s3d.box("RearWall", front_back_wall_length, SIDE_WALL_THICKNESS, WALL_HEIGHT + BASE_THICKNESS), y=REAR_Y - SIDE_WALL_THICKNESS / 2.0 - (FRONT_Y + REAR_Y) / 2.0, z=BASE_THICKNESS)
divider_length = 2.0 * DIVIDER_END
divider = s3d.at(s3d.box("CentralDivider", DIVIDER_WIDTH, divider_length, WALL_HEIGHT), z=BASE_THICKNESS)

s3d.join(base, left, right, front, rear, divider)