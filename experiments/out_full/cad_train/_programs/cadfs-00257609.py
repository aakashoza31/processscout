import sand3d as s3d

PLATE_WIDTH = 400
PLATE_LENGTH = 700
PLATE_THICKNESS = 12
TAB_WIDTH = 12
TAB_DEPTH = 50
TAB_HEIGHT = 50
END_OFFSET = 19
FAR_TAB_X = PLATE_WIDTH - END_OFFSET - TAB_WIDTH
FAR_EDGE_TAB_X = PLATE_WIDTH - TAB_WIDTH
HOLE_RADIUS = 3
HOLE_HEIGHT = PLATE_THICKNESS + TAB_HEIGHT - 20
HOLE_Y = TAB_DEPTH / 2
FAR_TAB_Y = 500

plate = s3d.at(s3d.box("plate", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS), x=0, y=0)
tabs = s3d.at(s3d.box("tabs", TAB_WIDTH, TAB_DEPTH, TAB_HEIGHT), x=0, y=0, z=PLATE_THICKNESS)
tabs = s3d.at(tabs, x=END_OFFSET + TAB_WIDTH / 2 - PLATE_WIDTH / 2, y=HOLE_Y - PLATE_LENGTH / 2)
far_near = s3d.at(s3d.copy(tabs), x=FAR_TAB_X + TAB_WIDTH / 2 - PLATE_WIDTH / 2)
far_tabs = s3d.at(s3d.copy(tabs), x=0 - PLATE_WIDTH / 2, y=FAR_TAB_Y + TAB_DEPTH / 2 - PLATE_LENGTH / 2)
far_edge = s3d.at(s3d.copy(tabs), x=FAR_EDGE_TAB_X + TAB_WIDTH / 2 - PLATE_WIDTH / 2, y=FAR_TAB_Y + TAB_DEPTH / 2 - PLATE_LENGTH / 2)
s3d.join(plate, tabs, far_near, far_tabs, far_edge)
s3d.hole(plate, HOLE_RADIUS * 2, depth=TAB_WIDTH + 2, on=[s3d.Frame((END_OFFSET + TAB_WIDTH / 2 - PLATE_WIDTH / 2, HOLE_Y - PLATE_LENGTH / 2, HOLE_HEIGHT), normal=(1, 0, 0)), s3d.Frame((FAR_TAB_X + TAB_WIDTH / 2 - PLATE_WIDTH / 2, HOLE_Y - PLATE_LENGTH / 2, HOLE_HEIGHT), normal=(1, 0, 0))])