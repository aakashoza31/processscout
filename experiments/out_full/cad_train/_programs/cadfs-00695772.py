import sand3d as s3d
LENGTH = 17.0
BASE_DEPTH = 6.0
BASE_THICKNESS = 2.0
WALL_THICKNESS = 2.0
WALL_HEIGHT = 10.0
REAR_WALL_LENGTH = 7.0
FILLET_RADIUS = 0.2
base = s3d.box("base", LENGTH, BASE_DEPTH, BASE_THICKNESS)
base = s3d.at(base, x=-LENGTH / 2, y=-BASE_DEPTH / 2)
main_wall = s3d.box("main_wall", LENGTH, WALL_THICKNESS, BASE_THICKNESS + WALL_HEIGHT)
main_wall = s3d.at(main_wall, x=-LENGTH / 2, y=-BASE_DEPTH + WALL_THICKNESS / 2)
rear_wall = s3d.box("rear_wall", REAR_WALL_LENGTH, WALL_THICKNESS, BASE_THICKNESS + WALL_HEIGHT)
rear_wall = s3d.at(rear_wall, x=-LENGTH + REAR_WALL_LENGTH / 2, y=WALL_THICKNESS / 2)
s3d.join(base, main_wall, rear_wall)
s3d.fillet(base, FILLET_RADIUS, edges="all")