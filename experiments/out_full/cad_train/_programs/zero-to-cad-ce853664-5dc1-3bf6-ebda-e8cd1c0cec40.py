import sand3d as s3d

STRAP_LENGTH = 80.0
STRAP_WIDTH = 20.0
STRAP_THICKNESS = 5.0
CORNER_RADIUS = 4.0
NOTCH_WIDTH = 6.0
NOTCH_DEPTH = 2.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 12.0
HOLE_COUNT = 5
HOLE_DEPTH = 3.5
RIB_HEIGHT = 2.0
RIB_WIDTH = 4.0
RIB_SPACING = 10.0
CHAMFER_SIZE = 0.8

strap = s3d.extrude("strap", s3d.rect(STRAP_LENGTH, STRAP_WIDTH, r=CORNER_RADIUS), STRAP_THICKNESS)
notch_x = -STRAP_LENGTH / 2 + 10.0 + NOTCH_WIDTH / 2
notch_y = -STRAP_WIDTH / 2 + NOTCH_DEPTH / 2
notch = s3d.at(s3d.box("notch", NOTCH_WIDTH, NOTCH_DEPTH, STRAP_THICKNESS), x=notch_x, y=notch_y)
s3d.cut(strap, notch)
s3d.hole(strap, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(x=-4.0))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, STRAP_THICKNESS, RIB_HEIGHT), z=STRAP_THICKNESS)
ribs = s3d.at(rib, on=s3d.grid(6, 1, RIB_SPACING).move(x=-5.0))
s3d.join(strap, ribs)
s3d.chamfer(strap, CHAMFER_SIZE, angle=30)
