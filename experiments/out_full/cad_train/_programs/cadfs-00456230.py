import sand3d as s3d

HALF_LENGTH = 60
HALF_WIDTH = 5
THICKNESS = 3
BOSS_RADIUS = 7
CENTER_HOLE_RADIUS = 2
SMALL_HOLE_RADIUS = 1.5
SMALL_HOLE_X = -31.5
SEGMENTS = 96

plate = s3d.extrude("Part", s3d.rect(2 * HALF_LENGTH, 2 * HALF_WIDTH), THICKNESS)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, THICKNESS), z=0)
s3d.join(plate, boss)
s3d.hole(plate, 2 * CENTER_HOLE_RADIUS)
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(SMALL_HOLE_X, 0))