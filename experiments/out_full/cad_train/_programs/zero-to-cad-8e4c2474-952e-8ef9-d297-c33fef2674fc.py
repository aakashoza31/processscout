import sand3d as s3d
OUTER_WIDTH = 80.0
OUTER_HEIGHT = 50.0
DEPTH = 20.0
THICKNESS = 4.0
NOTCH_WIDTH = 6.0
NOTCH_HEIGHT = 20.0
RIB_THICKNESS = 3.0
EDGE_CHAMFER = 0.8
INNER_WIDTH = OUTER_WIDTH - 2 * THICKNESS
INNER_HEIGHT = OUTER_HEIGHT - 2 * THICKNESS
NOTCH_CUT_DEPTH = OUTER_HEIGHT / 2
NOTCH_CENTER_X = OUTER_WIDTH / 2 - NOTCH_WIDTH / 2
NOTCH_CENTER_Y = -NOTCH_CUT_DEPTH / 2
shell = s3d.extrude("holder", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), DEPTH)
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(INNER_WIDTH, INNER_HEIGHT), DEPTH + THICKNESS), z=-THICKNESS / 2)
s3d.cut(shell, cavity)
notch = s3d.at(s3d.box("side notch", NOTCH_WIDTH, NOTCH_CUT_DEPTH + THICKNESS, NOTCH_HEIGHT), x=NOTCH_CENTER_X, y=NOTCH_CENTER_Y, z=-NOTCH_HEIGHT / 2)
s3d.cut(shell, notch)
rib_x = s3d.at(s3d.box("long rib", INNER_WIDTH, RIB_THICKNESS, DEPTH), z=0)
rib_y = s3d.at(s3d.box("cross rib", RIB_THICKNESS, INNER_HEIGHT, DEPTH), z=0)
s3d.join(shell, rib_x, rib_y)
s3d.chamfer(shell, EDGE_CHAMFER, edges="top", angle=30)