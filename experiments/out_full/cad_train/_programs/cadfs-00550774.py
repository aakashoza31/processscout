import sand3d as s3d

SQUARE_SIDE = 8.0
PLATE_THICKNESS = 3.0
BOSS_RADIUS = 3.0
BOSS_LENGTH = 5.0
BORE_RADIUS = 2.0

plate = s3d.extrude("Plate", s3d.rect(SQUARE_SIDE, SQUARE_SIDE), PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_LENGTH), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, BORE_RADIUS * 2, depth=BOSS_LENGTH, on=(0, 0, PLATE_THICKNESS + BOSS_LENGTH))