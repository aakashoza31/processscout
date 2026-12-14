import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
THICKNESS = 8.0
EDGE_BEVEL = 1.5
FILLET_RADIUS = 2.0
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 4.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 20.0
POCKET_CUT_DEPTH = 2.0
HOLE_DIAMETER = 4.0
CSK_DIAMETER = 7.0
CSK_ANGLE = 82.0
HOLE_X = 20.0

base = s3d.extrude("base", s3d.rect(WIDTH, DEPTH, chamfer=EDGE_BEVEL), THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="top")
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=THICKNESS)
s3d.join(base, boss)
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_CUT_DEPTH, on=base.face("bottom"))
s3d.hole(base, HOLE_DIAMETER, on=[(-HOLE_X, 0), (HOLE_X, 0)], csk=(CSK_DIAMETER, CSK_ANGLE))