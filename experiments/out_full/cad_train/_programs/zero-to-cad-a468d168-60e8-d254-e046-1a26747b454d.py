import sand3d as s3d
BODY_WIDTH = 80.0
BODY_DEPTH = 60.0
BODY_HEIGHT = 20.0
WALL_THICKNESS = 4.0
TAB_WIDTH = 30.0
TAB_THICKNESS = 6.0
EDGE_CHAMFER = 1.0
HONEYCOMB_SIDE = 4.0
BOLT_DIAMETER = 5.0
BOLT_PATTERN_RADIUS = 20.0
BOLT_PATTERN_COUNT = 8

body = s3d.box("Socket", BODY_WIDTH, BODY_DEPTH, BODY_HEIGHT)
s3d.chamfer(body, EDGE_CHAMFER, edges="top")
cavity = s3d.at(s3d.box("Cavity", BODY_WIDTH - 2 * WALL_THICKNESS, BODY_DEPTH - 2 * WALL_THICKNESS, BODY_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
tab = s3d.box("Mounting tab", TAB_WIDTH, TAB_THICKNESS, BODY_HEIGHT)
tab = s3d.at(tab, y=-BODY_DEPTH / 2 - TAB_THICKNESS / 2)
tab_y = s3d.at(s3d.copy(tab), y=BODY_DEPTH / 2 + TAB_THICKNESS / 2)
tab_left = s3d.at(s3d.copy(tab), x=-BODY_WIDTH / 2 - TAB_THICKNESS / 2, y=0, rz=90)
tab_right = s3d.at(s3d.copy(tab), x=BODY_WIDTH / 2 + TAB_THICKNESS / 2, y=0, rz=90)
s3d.join(body, tab, tab_y, tab_left, tab_right)
