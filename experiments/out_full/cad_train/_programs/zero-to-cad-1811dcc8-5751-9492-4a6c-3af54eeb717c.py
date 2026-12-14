import sand3d as s3d

WIDTH = 60.0
DEPTH = 30.0
HEIGHT = 12.0
WALL_THICKNESS = 4.0
HOLE_DIAMETER = 8.0
CHAMFER = 1.0
TAB_WIDTH = 10.0
TAB_DEPTH = 6.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_SPACING = 15.0

plate = s3d.box("plate", WIDTH, DEPTH, HEIGHT)
tabs = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_DEPTH, HEIGHT), on=[s3d.Frame((0, DEPTH / 2 + TAB_DEPTH / 2, 0)), s3d.Frame((0, -(DEPTH / 2 + TAB_DEPTH / 2), 0))])
ribs = s3d.at(s3d.box("rib", WALL_THICKNESS, RIB_WIDTH, RIB_HEIGHT), on=[s3d.Frame((WIDTH / 2, -DEPTH / 2 + WALL_THICKNESS, 0)), s3d.Frame((WIDTH / 2, -DEPTH / 2 + WALL_THICKNESS + RIB_SPACING, 0))])
s3d.join(plate, tabs, ribs)
s3d.hole(plate, HOLE_DIAMETER)
s3d.chamfer(plate, CHAMFER, edges="top")