import sand3d as s3d

PLATE_WIDTH = 80
PLATE_DEPTH = 80
PLATE_THICKNESS = 5
BOSS_RADIUS = 15
BOSS_HEIGHT = 8

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)