import sand3d as s3d

PLATE_HALF_WIDTH = 63.5
PLATE_HALF_HEIGHT = 38.1
PLATE_DEPTH = 38.1
BOSS_RADIUS = 25.4
BORE_RADIUS = 19.05
BOSS_DEPTH = 63.5

plate = s3d.box("Plate", 2 * PLATE_HALF_WIDTH, 2 * PLATE_HALF_HEIGHT, PLATE_DEPTH)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_DEPTH), z=0)
s3d.join(plate, boss)
s3d.hole(plate, 2 * BORE_RADIUS, depth=BOSS_DEPTH)