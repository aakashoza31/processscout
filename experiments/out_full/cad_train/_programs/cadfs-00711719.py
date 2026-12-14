import sand3d as s3d

HALF_SIDE = 25
OUTER_RADIUS = 17.5
BORE_RADIUS = 14
PLATE_DEPTH = 20
BOSS_DEPTH = 35
OFFSET = 25

plate = s3d.at(s3d.box("Plate", 2 * HALF_SIDE, 2 * HALF_SIDE, PLATE_DEPTH), z=OFFSET)
s3d.hole(plate, 2 * BORE_RADIUS)
boss = s3d.at(s3d.tube("Boss", 2 * OUTER_RADIUS, 2 * BORE_RADIUS, BOSS_DEPTH), z=OFFSET)
s3d.join(plate, boss)