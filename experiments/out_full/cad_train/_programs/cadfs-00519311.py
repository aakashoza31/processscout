import sand3d as s3d

PLATE_WIDTH = 2 * 70.22
PLATE_DEPTH = 2 * 54.89
PLATE_THICKNESS = 25.0
BOSS_RADIUS = 26.67
BOSS_HEIGHT = 40.0
CUT_X_RIGHT = 26.69
CUT_X_LEFT = -26.63
CUT_HEIGHT = 40.13

plate = s3d.box("Part", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
plane = s3d.Frame((CUT_X_RIGHT, 0, PLATE_THICKNESS), normal=(CUT_HEIGHT, 0, CUT_X_RIGHT - CUT_X_LEFT))
s3d.split(boss, plane, keep="below")
s3d.join(plate, boss)