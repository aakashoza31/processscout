import sand3d as s3d

CENTRAL_RADIUS = 15.0
CENTRAL_HEIGHT = 8.0
CENTRAL_HOLE_DIA = 5.0
TAB_WIDTH = 6.0
TAB_LENGTH = 20.0
TAB_THICKNESS = CENTRAL_HEIGHT
TAB_CHAMFER = 1.0
NUM_TABS = 4
OVERLAP = 0.2

hub = s3d.cylinder("Result", CENTRAL_RADIUS * 2, CENTRAL_HEIGHT)
inner_x = CENTRAL_RADIUS - OVERLAP
tab = s3d.extrude("Tab", s3d.poly([(inner_x, -TAB_WIDTH / 2), (inner_x + TAB_LENGTH - TAB_CHAMFER, -TAB_WIDTH / 2), (inner_x + TAB_LENGTH, -TAB_WIDTH / 2 + TAB_CHAMFER), (inner_x + TAB_LENGTH, TAB_WIDTH / 2 - TAB_CHAMFER), (inner_x + TAB_LENGTH - TAB_CHAMFER, TAB_WIDTH / 2), (inner_x, TAB_WIDTH / 2)]), TAB_THICKNESS)
tabs = s3d.at(tab, on=s3d.ring(NUM_TABS, 0, angle=360))
s3d.join(hub, tabs)
s3d.hole(hub, CENTRAL_HOLE_DIA)
