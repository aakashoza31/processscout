import sand3d as s3d

PLATE_WIDTH = 200
PLATE_HEIGHT = 200
PLATE_DEPTH = 25
BOSS_RADIUS = 12.5
BOSS_DEPTH = 25

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_DEPTH), x=25, z=PLATE_DEPTH)
bosses = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_DEPTH), x=80, z=PLATE_DEPTH)
s3d.join(plate, boss, bosses)