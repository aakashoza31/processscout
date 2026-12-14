import sand3d as s3d
PLATE_HALF_WIDTH = 99.73
PLATE_WIDTH = 2.0 * PLATE_HALF_WIDTH
PLATE_DEPTH = 25.4
INNER_RADIUS = 44.84
BOSS_OUTER_RADIUS = 57.54
BOSS_HEIGHT = 25.4
plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_WIDTH), PLATE_DEPTH)
boss = s3d.at(s3d.cylinder("boss", 2.0 * BOSS_OUTER_RADIUS, BOSS_HEIGHT), z=PLATE_DEPTH)
s3d.join(plate, boss)
s3d.hole(plate, 2.0 * INNER_RADIUS)
