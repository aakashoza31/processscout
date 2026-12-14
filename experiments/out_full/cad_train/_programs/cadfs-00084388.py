import sand3d as s3d

HALF_SIDE = 2.78
SIDE = 2 * HALF_SIDE
BODY_DEPTH = 3.175
BOSS_RADIUS = 1.5875
BOSS_DEPTH = 0.794

body = s3d.box("Part", SIDE, SIDE, BODY_DEPTH)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_DEPTH), z=BODY_DEPTH)
