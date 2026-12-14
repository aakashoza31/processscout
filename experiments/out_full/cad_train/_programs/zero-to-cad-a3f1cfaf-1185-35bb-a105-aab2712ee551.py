import sand3d as s3d

WIDTH = 50.0
DEPTH = 30.0
THICKNESS = 10.0
CORNER_RADIUS = 1.5
HOLE_DIAMETER = 8.0
TOP_FILLET_RADIUS = 1.0
BOTTOM_CHAMFER = 0.8
NOTCH_WIDTH = 6.0
NOTCH_DEPTH = 8.0
RIB_WIDTH = 12.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 5.0
RIB_OFFSET = 10.0

base = s3d.extrude("Spacer", s3d.rect(WIDTH, DEPTH, r=CORNER_RADIUS), THICKNESS)
s3d.hole(base, HOLE_DIAMETER)
notch = s3d.at(s3d.box("notch", NOTCH_WIDTH, NOTCH_DEPTH, THICKNESS + 1), y=DEPTH / 2 + NOTCH_WIDTH / 2)
s3d.cut(base, notch)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=RIB_OFFSET, z=THICKNESS)
s3d.join(base, rib)
s3d.fillet(base, TOP_FILLET_RADIUS, edges="top")
s3d.chamfer(base, BOTTOM_CHAMFER, edges="bottom")