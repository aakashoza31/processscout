import sand3d as s3d

OUTER_RADIUS = 140.0
BORE_RADIUS = 5.0
PLATE_THICKNESS = 10.0
FEATURE_OFFSET = 25.0
BOSS_X = 125.0
BOSS_Y = 0.0
BOSS_RADIUS = 7.5
BOSS_HEIGHT = 10.0

plate = s3d.cylinder("Plate", OUTER_RADIUS * 2, PLATE_THICKNESS)
plate = s3d.at(plate, z=FEATURE_OFFSET)
s3d.hole(plate, BORE_RADIUS * 2)
boss = s3d.cylinder("Raised circular feature", BOSS_RADIUS * 2, BOSS_HEIGHT)
boss = s3d.at(boss, x=BOSS_X, y=BOSS_Y, z=FEATURE_OFFSET + PLATE_THICKNESS)
s3d.join(plate, boss)