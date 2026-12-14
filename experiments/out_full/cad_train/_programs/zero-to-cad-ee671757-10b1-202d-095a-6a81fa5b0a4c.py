import sand3d as s3d

PANEL_WIDTH = 80
PANEL_HEIGHT = 120
PANEL_THICKNESS = 5
CORNER_RADIUS = 5
TAB_WIDTH = 20
TAB_HEIGHT = 30
MARGIN = 10
HOLE_DIAMETER = 9
HOLE_SPACING = 15
CHAMFER_DISTANCE = 1
POCKET_WIDTH = 30
POCKET_HEIGHT = 20

panel = s3d.extrude("panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, r=CORNER_RADIUS), PANEL_THICKNESS)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, PANEL_THICKNESS), x=PANEL_WIDTH / 2 + TAB_WIDTH / 2)
s3d.join(panel, tab)
s3d.pocket(panel, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=PANEL_THICKNESS / 2, on=panel.face("top").move(y=-PANEL_HEIGHT / 4))
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(5, 1, HOLE_SPACING).move(x=-PANEL_WIDTH / 2 + MARGIN))
s3d.chamfer(panel, CHAMFER_DISTANCE, edges="top")