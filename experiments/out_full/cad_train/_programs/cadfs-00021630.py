import sand3d as s3d

PLATE_LENGTH = 2 * 22.7965
PLATE_WIDTH = 2 * 10.1854
PLATE_THICKNESS = 3.2258
BOSS_OFFSET = 12.8905
BOSS_RADIUS = 7.9375
BOSS_DEPTH = 11.8364
PLATE_BOTTOM = 25.4

plate = s3d.box("Part", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.at(plate, z=PLATE_BOTTOM)
boss = s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_DEPTH)
bosses = s3d.at(boss, on=s3d.grid(2, 1, 2 * BOSS_OFFSET), z=PLATE_BOTTOM - BOSS_DEPTH)
s3d.join(plate, bosses)