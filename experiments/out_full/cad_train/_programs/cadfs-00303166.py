import sand3d as s3d

BASE_DEPTH = 20.0
THROUGH_HOLE_DIAMETER = 20.0
BOSS_DIAMETER = 23.97
BOSS_DEPTH = 2.0
BOSS_EDGE_RADIUS = 1.0
HEX_DIAMETER = 10.49
HEX_CUT_DEPTH = 1.0
FLAT_HALF_WIDTH = 6.93
SIDE_X_OUTER = 16.45
SIDE_X_INNER = 9.53
FLAT_Y = 15.0

# Outline points mark the flats, angled shoulders, and the rounded-tip extrema.
OUTLINE = [(-FLAT_HALF_WIDTH, FLAT_Y), (FLAT_HALF_WIDTH, FLAT_Y), (SIDE_X_INNER, 13.5), (SIDE_X_OUTER, 1.5), (16.86, 0), (SIDE_X_OUTER, -1.5), (SIDE_X_INNER, -13.5), (FLAT_HALF_WIDTH, -FLAT_Y), (-FLAT_HALF_WIDTH, -FLAT_Y), (-SIDE_X_INNER, -13.5), (-SIDE_X_OUTER, -1.5), (-16.86, 0), (-SIDE_X_OUTER, 1.5), (-SIDE_X_INNER, 13.5)]
base = s3d.extrude("Base", s3d.poly(OUTLINE, fillet=0.8), BASE_DEPTH)
s3d.hole(base, THROUGH_HOLE_DIAMETER)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_DEPTH), z=BASE_DEPTH)
s3d.fillet(boss, BOSS_EDGE_RADIUS, edges="top")
s3d.join(base, boss)
s3d.pocket(base, s3d.polygon(6, HEX_DIAMETER), depth=HEX_CUT_DEPTH, on=base.face("top"))