import sand3d as s3d

PLATE_HALF = 14.9
PLATE_THICKNESS = 1.25
BOSS_DEPTH = 4.0
BOSS_EDGE = 13.7
BOSS_INNER_X = 11.7
BOSS_INNER_Y_LOW = 9.7
BOSS_INNER_Y_HIGH = 12.2
BOSS_TOP_X = 10.45
BOSS_TOP_Y = 13.7
BOSS_FILLET_RADIUS = 0.5

plate = s3d.extrude("Plate", s3d.rect(2 * PLATE_HALF, 2 * PLATE_HALF), PLATE_THICKNESS)
boss = s3d.extrude("Boss", s3d.poly([
    (0, -BOSS_EDGE),
    (BOSS_EDGE, -BOSS_EDGE),
    (BOSS_EDGE, 8.8),
    (BOSS_INNER_X, BOSS_INNER_Y_LOW),
    (BOSS_INNER_X, BOSS_INNER_Y_HIGH),
    (BOSS_TOP_X, BOSS_TOP_Y),
    (0, BOSS_TOP_Y),
    (-BOSS_TOP_X, BOSS_TOP_Y),
    (-BOSS_INNER_X, BOSS_INNER_Y_HIGH),
    (-BOSS_INNER_X, BOSS_INNER_Y_LOW),
    (-BOSS_EDGE, 8.8),
    (-BOSS_EDGE, -BOSS_EDGE),
]), BOSS_DEPTH)
boss = s3d.at(boss, z=-BOSS_DEPTH)
s3d.join(plate, boss)
s3d.soften(plate, BOSS_FILLET_RADIUS, angle=30)