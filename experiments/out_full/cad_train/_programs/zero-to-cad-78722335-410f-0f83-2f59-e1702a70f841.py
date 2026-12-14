import sand3d as s3d

WIDTH = 70.0
DEPTH = 40.0
HEIGHT = 20.0
GROOVE_LENGTH = 50.0
GROOVE_WIDTH = 10.0
GROOVE_DEPTH = 5.0
TAB_CUT_WIDTH = 15.0
TAB_CUT_DEPTH = 8.0
TAB_CUT_OFFSET = 5.0
BOSS_DIAMETER = 12.0
HOLE_DIA = 4.0
HOLE1_X = 20.0
HOLE2_X = 55.0
HOLE_Y = 0.0
CHAMFER = 0.5

body = s3d.box("Part", WIDTH, DEPTH, HEIGHT)
s3d.at(body, y=-DEPTH / 2)
s3d.chamfer(body, CHAMFER)
tab = s3d.at(s3d.box("Tab recess", TAB_CUT_WIDTH, HEIGHT / 2, TAB_CUT_DEPTH), x=WIDTH / 2 - TAB_CUT_OFFSET - TAB_CUT_WIDTH / 2, y=-DEPTH + HEIGHT / 4, z=(HEIGHT - TAB_CUT_DEPTH) / 2)
s3d.cut(body, tab)
groove = s3d.at(s3d.box("Top groove", GROOVE_LENGTH, GROOVE_WIDTH, GROOVE_DEPTH), x=-GROOVE_LENGTH / 2, y=-DEPTH / 2, z=HEIGHT - GROOVE_DEPTH)
s3d.cut(body, groove)
s3d.hole(body, HOLE_DIA, on=[(HOLE1_X - WIDTH / 2, HOLE_Y - DEPTH / 2), (HOLE2_X - WIDTH / 2, HOLE_Y - DEPTH / 2)])