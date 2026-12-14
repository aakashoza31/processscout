import sand3d as s3d

BASE_RADIUS = 75
BASE_DEPTH = 12.7
BOSS_RADIUS = 59.25
BOSS_DEPTH = 8.89
LARGE_HOLE_RADIUS = 10
LARGE_HOLE_DEPTH = 25.4
SMALL_HOLE_RADIUS = 5.51
SMALL_HOLE_DEPTH = 25.4

# Specified mounting-hole centres, rounded to 0.01 mm.
LARGE_HOLE_CENTRES = [(-26.31, 14.44), (28.17, 14.44), (0, -33.47)]
# Specified small-hole centre near the outer rim, rounded to 0.01 mm.
SMALL_HOLE_CENTRE = (0, 67.63)

base = s3d.cylinder("ParametricSolid", 2 * BASE_RADIUS, BASE_DEPTH)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_DEPTH), on=base.face("top"))
s3d.join(base, boss)
s3d.hole(base, 2 * LARGE_HOLE_RADIUS, depth=LARGE_HOLE_DEPTH, on=LARGE_HOLE_CENTRES)
s3d.hole(base, 2 * SMALL_HOLE_RADIUS, depth=SMALL_HOLE_DEPTH, on=SMALL_HOLE_CENTRE)