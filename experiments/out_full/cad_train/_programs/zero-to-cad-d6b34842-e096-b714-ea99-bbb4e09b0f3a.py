import sand3d as s3d
OUTER_RADIUS = 30.0
OUTER_HEIGHT = 20.0
HUB_INNER_RADIUS = 12.0
BOSS_HEIGHT = 6.0
BOSS_EXTENSION = 2.0
BOSS_RADIUS = HUB_INNER_RADIUS + BOSS_EXTENSION
SET_SCREW_RADIUS = 1.2
CHAMFER_DIST = 1.0
GROOVE_DEPTH = 1.5
GROOVE_Z = OUTER_HEIGHT / 2
CAVITY_HEIGHT = OUTER_HEIGHT - BOSS_HEIGHT
SET_SCREW_CUT_HEIGHT = BOSS_HEIGHT + 2.0
GROOVE_RADIUS = OUTER_RADIUS - 0.5
CUTTER_EXTRA_DEPTH = OUTER_HEIGHT + 2.0
CUTTER_CENTER_Z = OUTER_HEIGHT / 2

result = s3d.cylinder("Result", OUTER_RADIUS * 2, OUTER_HEIGHT)
cavity = s3d.at(s3d.cylinder("Hub cavity cutter", HUB_INNER_RADIUS * 2, CAVITY_HEIGHT), z=0)
s3d.cut(result, cavity)
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
s3d.join(result, boss)
s3d.hole(result, SET_SCREW_RADIUS * 2)
groove = s3d.at(s3d.cylinder("Groove cutter", GROOVE_RADIUS * 2, GROOVE_DEPTH), z=GROOVE_Z - GROOVE_DEPTH / 2)
s3d.cut(result, groove)
s3d.chamfer(result, CHAMFER_DIST, edges="bottom")