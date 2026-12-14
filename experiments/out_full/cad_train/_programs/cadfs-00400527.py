import sand3d as s3d

PLATE_SIDE = 15.0
PLATE_DEPTH = 2.0
BOSS_RADIUS = 4.0
BOSS_HEIGHT = 5.0
CIRCLE_SEGMENTS = 96

plate = s3d.box("Plate", PLATE_SIDE, PLATE_SIDE, PLATE_DEPTH)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_DEPTH)
s3d.join(plate, boss)