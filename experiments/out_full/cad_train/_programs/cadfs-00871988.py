import sand3d as s3d

PLATE_LENGTH = 137.16
PLATE_WIDTH = 13.97
PLATE_THICKNESS = 2.286
EDGE_RADIUS = 2.54
BOSS_RADIUS = 1.016
BOSS_HEIGHT = 1.27
BOSS_X_OFFSET = 55.88
BOSS_Y_OFFSET = 1.37

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.fillet(plate, EDGE_RADIUS, edges="all")
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, PLATE_THICKNESS + BOSS_HEIGHT)
boss = s3d.at(boss, x=-BOSS_X_OFFSET, y=BOSS_Y_OFFSET)
other_boss = s3d.at(s3d.copy(boss), x=BOSS_X_OFFSET, y=BOSS_Y_OFFSET)
s3d.join(plate, boss, other_boss)