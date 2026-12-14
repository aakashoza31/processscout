import sand3d as s3d

WIDTH = 70.0
DEPTH = 20.0
HEIGHT = 10.0
TAB_LENGTH = 15.0
TAB_WIDTH = 8.0
CAVITY_WIDTH = 30.0
CAVITY_DEPTH = 5.0
CAVITY_HEIGHT = 6.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 3.0
CBORE_DIAMETER = 5.0
CBORE_DEPTH = 3.0

plate = s3d.box("Base", WIDTH, DEPTH, HEIGHT)
tab = s3d.at(s3d.box("Tab", TAB_LENGTH, TAB_WIDTH, HEIGHT), y=DEPTH / 2 + TAB_WIDTH / 2)
s3d.join(plate, tab)
# The underside pocket enters from the bottom and stops five millimetres into the plate.
s3d.pocket(plate, s3d.rect(CAVITY_WIDTH, CAVITY_HEIGHT), depth=CAVITY_DEPTH, on=plate.face("bottom"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, 40.0), cbore=(CBORE_DIAMETER, CBORE_DEPTH))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="all", angle=30.0)
s3d.soften(plate, FILLET_RADIUS, angle=30.0)