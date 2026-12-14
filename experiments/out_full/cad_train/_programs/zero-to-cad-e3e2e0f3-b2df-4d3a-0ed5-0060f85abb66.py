import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
THICKNESS = 4.0
FILLET_RADIUS = 2.0
VENT_WIDTH = 40.0
VENT_HEIGHT = 2.0
TAB_WIDTH = 10.0
TAB_DEPTH = 3.0
TAB_OVERLAP = 0.5
TAB_OFFSET = 5.0
CHAMFER_DIST = 0.2
HOLE_DIAMETER = 3.0
CBORE_DIAMETER = 5.0
CBORE_DEPTH = 2.0

plate = s3d.box("Plate", WIDTH, DEPTH, THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.cut(plate, s3d.extrude("Vent cutter", s3d.rect(VENT_WIDTH, VENT_HEIGHT), THICKNESS))
tab_y = -DEPTH / 2 + TAB_OFFSET + TAB_WIDTH / 2
tab_x = WIDTH / 2 - TAB_DEPTH / 2 + TAB_OVERLAP
tab = s3d.box("Tab", TAB_DEPTH, TAB_WIDTH, THICKNESS)
tabs = s3d.at(tab, on=[s3d.Frame((tab_x, tab_y, 0)), s3d.Frame((-tab_x, tab_y, 0))])
s3d.join(plate, tabs)
s3d.chamfer(plate, CHAMFER_DIST, edges="side")
s3d.hole(plate, HOLE_DIAMETER, on=[(-WIDTH / 2 + 20.0, 0), (-WIDTH / 2 + 60.0, 0)], cbore=(CBORE_DIAMETER, CBORE_DEPTH))