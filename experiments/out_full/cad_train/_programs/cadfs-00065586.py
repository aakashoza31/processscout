import sand3d as s3d

SQUARE_HALF = 8.0
BASE_DEPTH = 9.5
BOSS_OFFSET = 4.0
BOSS_RADIUS = 2.5
BOSS_HEIGHT = 1.6

part = s3d.box("Part", 2 * SQUARE_HALF, 2 * SQUARE_HALF, BASE_DEPTH)
bosses = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), on=s3d.grid(2, 2, 2 * BOSS_OFFSET, 2 * BOSS_OFFSET), z=BASE_DEPTH)
s3d.join(part, bosses)