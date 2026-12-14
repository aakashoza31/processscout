import sand3d as s3d

HALF_WIDTH = 1270
HALF_HEIGHT = 635
PLATE_DEPTH = 127
BOSS_OFFSET = 349.25
BOSS_RADIUS = 63.5
BOSS_DEPTH = 254

plate = s3d.box("Plate", 2 * HALF_WIDTH, 2 * HALF_HEIGHT, PLATE_DEPTH)
bosses = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_DEPTH), x=-BOSS_OFFSET, z=PLATE_DEPTH)
other_boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_DEPTH), x=BOSS_OFFSET, z=PLATE_DEPTH)
s3d.join(plate, bosses, other_boss)