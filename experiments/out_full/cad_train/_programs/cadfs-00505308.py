import sand3d as s3d

PLATE_WIDTH = 20
PLATE_HEIGHT = 30
PLATE_DEPTH = 3
BOSS_RADIUS = 1.5
BOSS_DEPTH = 5
BOSS_X = -3.69
BOSS_Y = 0

plate = s3d.at(s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH), x=0, y=0)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_DEPTH), x=BOSS_X, y=BOSS_Y, z=PLATE_DEPTH)
s3d.join(plate, boss)