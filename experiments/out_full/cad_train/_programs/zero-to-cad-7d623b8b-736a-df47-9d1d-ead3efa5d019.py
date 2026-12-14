import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS_BASE = 15.0
STEP_HEIGHT = 20.0
STEP_WIDTH = 5.0
CLAMP_HEIGHT = 60.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 1.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 40.0
TAB_THICKNESS = 8.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0
OVERLAP = 2.0

body = s3d.revolve("RevolvedBody", [(0, 0), (INNER_RADIUS_BASE, 0), (INNER_RADIUS_BASE, STEP_HEIGHT), (INNER_RADIUS_BASE + STEP_WIDTH, STEP_HEIGHT), (OUTER_RADIUS, CLAMP_HEIGHT), (0, CLAMP_HEIGHT)])
s3d.fillet(body, FILLET_RADIUS, edges="all")
body = s3d.at(body, x=-3.0)
tab_x_min = OUTER_RADIUS - OVERLAP - 3.0
tab_x_max = tab_x_min + TAB_THICKNESS
tab = s3d.box("Tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT)
tab = s3d.at(tab, x=(tab_x_min + tab_x_max) / 2, z=CLAMP_HEIGHT - TAB_HEIGHT)
s3d.join(body, tab)
s3d.hole(body, HOLE_DIAMETER, depth=TAB_THICKNESS + 2.0, on=[s3d.Frame((tab_x_min + TAB_THICKNESS / 2, 0, CLAMP_HEIGHT - TAB_HEIGHT / 2 - HOLE_SPACING / 2), (1, 0, 0)), s3d.Frame((tab_x_min + TAB_THICKNESS / 2, 0, CLAMP_HEIGHT - TAB_HEIGHT / 2 + HOLE_SPACING / 2), (1, 0, 0))])
s3d.chamfer(body, CHAMFER_DIST, edges="all")