import sand3d as s3d

WIDTH = 50.0
DEPTH = 30.0
BASE_THICKNESS = 6.0
TAB_WIDTH = 15.0
TAB_HEIGHT = 8.0
RIB_WIDTH = 20.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 4.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 5.0
CHAMFER = 0.5

base = s3d.extrude("base", s3d.rect(WIDTH, DEPTH), BASE_THICKNESS)
tab = s3d.at(s3d.extrude("tab", s3d.rect(TAB_WIDTH, TAB_HEIGHT), BASE_THICKNESS), y=DEPTH / 2 + TAB_HEIGHT / 2)
s3d.join(base, tab)
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=base.face("top"))
s3d.chamfer(base, CHAMFER, edges="top bottom")