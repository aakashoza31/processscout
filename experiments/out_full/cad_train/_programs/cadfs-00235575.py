import sand3d as s3d

OUTER_RADIUS = 56.17
FLANGE_INNER_RADIUS = 35.91
BORE_RADIUS = 29.65
FLANGE_START = 40.08
FLANGE_END = 49.62
BOSS_START = 30.25
BOSS_END = 53.19
HOLE_CIRCLE_RADIUS = 46.24
HOLE_RADIUS = 5.4
HOLE_COUNT = 6
EDGE_ROUND = 2.54

FLANGE_THICKNESS = FLANGE_END - FLANGE_START
BOSS_THICKNESS = BOSS_END - BOSS_START
BORE_DEPTH = BOSS_THICKNESS + 4 * EDGE_ROUND

flange = s3d.extrude("flange", s3d.circle(2 * OUTER_RADIUS), FLANGE_THICKNESS)
flange = s3d.at(flange, z=0)
boss = s3d.extrude("boss", s3d.circle(2 * FLANGE_INNER_RADIUS), BOSS_THICKNESS)
boss = s3d.at(boss, z=BOSS_START - FLANGE_START)
flange = s3d.at(flange, z=0)
flange = s3d.join(flange, boss)
s3d.fillet(flange, EDGE_ROUND, edges="all")
flange = s3d.at(flange, z=0)
s3d.hole(flange, 2 * BORE_RADIUS, depth=None)
s3d.hole(flange, 2 * HOLE_RADIUS, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS))