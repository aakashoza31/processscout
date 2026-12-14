import sand3d as s3d

X_LEFT = -50.88
X_INNER_LEFT = -48.88
X_PLATFORM_LEFT = -46.88
X_PLATFORM_STEP = 9.62
X_PLATFORM_RIGHT = 19.62
X_INNER_RIGHT = 27.12
X_RIGHT = 33.12
Y_FRONT = -41.57
Y_FRONT_INNER = -37.57
Y_FRONT_RAIL = -35.57
Y_BACK_INNER = -1.57
Y_BACK = 6.43
Y_PLATFORM_BACK = 0.427
BASE_THICKNESS = 3.0
SIDE_HEIGHT = 11.0
PLATFORM_HEIGHT = 4.5
REAR_HEIGHT = 13.0
THIN_WALL = 4.0
RAIL_HEIGHT = 2.0
X_CENTER = (X_LEFT + X_RIGHT) / 2
Y_CENTER = (Y_FRONT + Y_BACK) / 2

base = s3d.box("mesh", X_RIGHT-X_LEFT, Y_BACK-Y_FRONT, BASE_THICKNESS)
left_outer_wall = s3d.box("left_outer_wall", X_INNER_LEFT-X_LEFT, Y_BACK-Y_FRONT, SIDE_HEIGHT)
left_outer_wall = s3d.at(left_outer_wall, x=(X_LEFT+X_INNER_LEFT)/2-X_CENTER, y=(Y_FRONT+Y_BACK)/2-Y_CENTER)
right_outer_wall = s3d.box("right_outer_wall", X_RIGHT-X_INNER_RIGHT, Y_BACK-Y_FRONT, SIDE_HEIGHT)
right_outer_wall = s3d.at(right_outer_wall, x=(X_INNER_RIGHT+X_RIGHT)/2-X_CENTER, y=(Y_FRONT+Y_BACK)/2-Y_CENTER)
rear_outer_wall = s3d.box("rear_outer_wall", X_RIGHT-X_LEFT, Y_BACK-Y_PLATFORM_BACK, REAR_HEIGHT)
rear_outer_wall = s3d.at(rear_outer_wall, y=(Y_PLATFORM_BACK+Y_BACK)/2-Y_CENTER)
front_left_lip = s3d.box("front_left_lip", X_PLATFORM_LEFT-X_LEFT, Y_FRONT_INNER-Y_FRONT, SIDE_HEIGHT)
front_left_lip = s3d.at(front_left_lip, x=(X_LEFT+X_PLATFORM_LEFT)/2-X_CENTER, y=(Y_FRONT+Y_FRONT_INNER)/2-Y_CENTER)
front_right_lip = s3d.box("front_right_lip", X_RIGHT-X_PLATFORM_RIGHT, Y_FRONT_INNER-Y_FRONT, SIDE_HEIGHT)
front_right_lip = s3d.at(front_right_lip, x=(X_PLATFORM_RIGHT+X_RIGHT)/2-X_CENTER, y=(Y_FRONT+Y_FRONT_INNER)/2-Y_CENTER)
inner_platform = s3d.box("inner_platform", X_PLATFORM_RIGHT-X_PLATFORM_LEFT, Y_PLATFORM_BACK-Y_FRONT_RAIL, PLATFORM_HEIGHT)
inner_platform = s3d.at(inner_platform, x=(X_PLATFORM_LEFT+X_PLATFORM_RIGHT)/2-X_CENTER, y=(Y_FRONT_RAIL+Y_PLATFORM_BACK)/2-Y_CENTER, z=BASE_THICKNESS)
platform_left_extension = s3d.box("platform_left_extension", X_PLATFORM_STEP-X_PLATFORM_LEFT, Y_BACK_INNER-Y_PLATFORM_BACK, PLATFORM_HEIGHT)
platform_left_extension = s3d.at(platform_left_extension, x=(X_PLATFORM_LEFT+X_PLATFORM_STEP)/2-X_CENTER, y=(Y_PLATFORM_BACK+Y_BACK_INNER)/2-Y_CENTER, z=BASE_THICKNESS)
platform_right_extension = s3d.box("platform_right_extension", X_INNER_RIGHT-X_PLATFORM_RIGHT, Y_BACK_INNER-Y_PLATFORM_BACK, PLATFORM_HEIGHT)
platform_right_extension = s3d.at(platform_right_extension, x=(X_PLATFORM_RIGHT+X_INNER_RIGHT)/2-X_CENTER, y=(Y_PLATFORM_BACK+Y_BACK_INNER)/2-Y_CENTER, z=BASE_THICKNESS)
front_platform_step = s3d.box("front_platform_step", X_PLATFORM_RIGHT-X_PLATFORM_LEFT, Y_FRONT_RAIL-Y_FRONT_INNER, RAIL_HEIGHT)
front_platform_step = s3d.at(front_platform_step, x=(X_PLATFORM_LEFT+X_PLATFORM_RIGHT)/2-X_CENTER, y=(Y_FRONT_INNER+Y_FRONT_RAIL)/2-Y_CENTER, z=BASE_THICKNESS)
rear_inner_rail = s3d.box("rear_inner_rail", X_INNER_RIGHT-X_PLATFORM_RIGHT, Y_PLATFORM_BACK-Y_BACK_INNER, SIDE_HEIGHT)
rear_inner_rail = s3d.at(rear_inner_rail, x=(X_PLATFORM_RIGHT+X_INNER_RIGHT)/2-X_CENTER, y=(Y_BACK_INNER+Y_PLATFORM_BACK)/2-Y_CENTER, z=BASE_THICKNESS)
left_inner_wall = s3d.box("left_inner_wall", X_INNER_LEFT-X_PLATFORM_LEFT, Y_PLATFORM_BACK-Y_BACK_INNER, SIDE_HEIGHT)
left_inner_wall = s3d.at(left_inner_wall, x=(X_PLATFORM_LEFT+X_INNER_LEFT)/2-X_CENTER, y=(Y_BACK_INNER+Y_PLATFORM_BACK)/2-Y_CENTER, z=BASE_THICKNESS)
mesh = s3d.join(base, left_outer_wall, right_outer_wall, rear_outer_wall, front_left_lip, front_right_lip, inner_platform, platform_left_extension, platform_right_extension, front_platform_step, rear_inner_rail, left_inner_wall)