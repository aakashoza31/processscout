import sand3d as s3d

OUTER_RADIUS = 30
BOSS_RADIUS = 6
PLATE_THICKNESS = 4
BOSS_HEIGHT = 6

plate = s3d.cylinder("Plate", 2 * OUTER_RADIUS, PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)