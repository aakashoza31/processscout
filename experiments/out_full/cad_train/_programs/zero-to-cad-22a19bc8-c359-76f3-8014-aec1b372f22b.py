import sand3d as s3d

WIDTH = 70.0
DEPTH = 30.0
HEIGHT = 15.0
TAB_WIDTH = 20.0
TAB_DEPTH = 12.0
CHAMFER = 1.5
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 6.0
GROOVE_OUTER_RADIUS = 12.0
GROOVE_INNER_RADIUS = 9.0
GROOVE_DEPTH = 3.0
HOLE_OFFSET = 25.0
HOLE_DIA = 5.0
HOLE_CBORE_DIA = 8.0
HOLE_CBORE_DEPTH = 4.0

base = s3d.at(s3d.box("base", WIDTH, DEPTH, HEIGHT), x=-TAB_WIDTH / 2)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_DEPTH, HEIGHT), x=WIDTH / 2 + TAB_WIDTH / 2 - TAB_WIDTH / 2)
s3d.join(base, tab)
s3d.chamfer(base, CHAMFER, angle=1.0)
groove = s3d.tube("groove", GROOVE_OUTER_RADIUS * 2, GROOVE_INNER_RADIUS * 2, GROOVE_DEPTH)
groove = s3d.at(groove, x=-TAB_WIDTH / 2, z=HEIGHT - GROOVE_DEPTH)
s3d.cut(base, groove)
s3d.hole(base, HOLE_DIA, cbore=(HOLE_CBORE_DIA, HOLE_CBORE_DEPTH), on=[(-HOLE_OFFSET - TAB_WIDTH / 2, 0), (HOLE_OFFSET - TAB_WIDTH / 2, 0)])
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=-TAB_WIDTH / 2, z=HEIGHT)
s3d.join(base, boss)