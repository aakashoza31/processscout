import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 40.0
WALL_THICKNESS = 3.0
HEIGHT = 5.0
CHAMFER = 0.5
TAB_WIDTH = 10.0
TAB_HEIGHT = 12.0
HOLE_DIA = 5.5
CBORE_DIA = 8.5
CBORE_DEPTH = 2.0

rim = s3d.extrude("rim", s3d.rect(OUTER_WIDTH, OUTER_DEPTH), HEIGHT)
tab = s3d.at(s3d.box("attachment tab", TAB_WIDTH + 2 * WALL_THICKNESS / 1000, TAB_HEIGHT, HEIGHT), x=OUTER_WIDTH / 2 + TAB_WIDTH / 2 - WALL_THICKNESS / 1000)
s3d.join(rim, tab)
s3d.pocket(rim, s3d.rect(OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS), depth=HEIGHT, on=rim.face("top"))
s3d.chamfer(rim, CHAMFER, edges="side")