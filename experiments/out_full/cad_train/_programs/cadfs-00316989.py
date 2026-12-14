import sand3d as s3d

BASE_WIDTH = 73
BASE_DEPTH = 58
BASE_THICKNESS = 13
BASE_INNER_X0 = 5.21
BASE_INNER_X1 = 68.46
BASE_INNER_Y0 = -4.73
BASE_INNER_Y1 = -51.71
BASE_FLOOR = 2
WALL_WIDTH = 90
WALL_DEPTH = 15
WALL_HEIGHT = 55
TRAY_WIDTH = 31
TRAY_DEPTH = 21
TRAY_HEIGHT = 10
TRAY_X0 = 0
TRAY_Y0 = -79
TRAY_Z0 = 10
TRAY_INNER_X0 = 3
TRAY_INNER_X1 = 28
TRAY_INNER_Y0 = -76
TRAY_INNER_Y1 = -61
TRAY_FLOOR = 2
WINDOW_X0 = 9.94
WINDOW_X1 = 23.07
WINDOW_X2 = 39.55
WINDOW_X3 = 53.89
WINDOW_X4 = 68.41
WINDOW_X5 = 82.53
WINDOW_Z0 = 22.21
WINDOW_Z1 = 45.03

base = s3d.at(s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS), x=-8.5, y=3)
wall = s3d.at(s3d.box("wall", WALL_WIDTH, WALL_DEPTH, WALL_HEIGHT), y=39.5)
tray = s3d.at(s3d.box("rear_tray", TRAY_WIDTH, TRAY_DEPTH, TRAY_HEIGHT), x=-29.5, y=-36.5, z=TRAY_Z0)
s3d.join(base, wall, tray)

base_recess = s3d.at(s3d.box("base_recess", BASE_INNER_X1 - BASE_INNER_X0, BASE_INNER_Y0 - BASE_INNER_Y1, BASE_THICKNESS - BASE_FLOOR + 1), x=(BASE_INNER_X0 + BASE_INNER_X1) / 2 - 45, y=(BASE_INNER_Y1 + BASE_INNER_Y0) / 2 + 32, z=BASE_FLOOR)
tray_recess = s3d.at(s3d.box("tray_recess", TRAY_INNER_X1 - TRAY_INNER_X0, TRAY_INNER_Y1 - TRAY_INNER_Y0, TRAY_HEIGHT - TRAY_FLOOR + 1), x=(TRAY_INNER_X0 + TRAY_INNER_X1) / 2 - 45, y=(TRAY_INNER_Y0 + TRAY_INNER_Y1) / 2 + 32, z=TRAY_Z0 + TRAY_FLOOR)
window_depth = WALL_DEPTH + 2
window_height = WINDOW_Z1 - WINDOW_Z0
window_y = WALL_DEPTH / 2 + 32
window_0 = s3d.at(s3d.box("window_0", WINDOW_X1 - WINDOW_X0, window_depth, window_height), x=(WINDOW_X0 + WINDOW_X1) / 2 - 45, y=window_y, z=WINDOW_Z0)
window_1 = s3d.at(s3d.box("window_1", WINDOW_X3 - WINDOW_X2, window_depth, window_height), x=(WINDOW_X2 + WINDOW_X3) / 2 - 45, y=window_y, z=WINDOW_Z0)
window_2 = s3d.at(s3d.box("window_2", WINDOW_X5 - WINDOW_X4, window_depth, window_height), x=(WINDOW_X4 + WINDOW_X5) / 2 - 45, y=window_y, z=WINDOW_Z0)
s3d.cut(base, base_recess, tray_recess, window_0, window_1, window_2)