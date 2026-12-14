import sand3d as s3d

WIDTH = 80.0
HEIGHT = 80.0
THICKNESS = 10.0
CHAMFER = 0.8
SLOT_WIDTH = 30.0
SLOT_HEIGHT = 12.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 70.0
RIB_DEPTH = 5.0
RIB_SPACING = 15.0
RIB_COUNT = 5
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 6.0
HOLE_X_SPACING = 20.0
HOLE_Y_SPACING = 20.0
HOLE_X_COUNT = 4
HOLE_Y_COUNT = 3
RIB_OVERLAP = 0.5

plate = s3d.at(s3d.extrude("SquareWallBracket", s3d.rect(WIDTH, HEIGHT, chamfer=CHAMFER), THICKNESS), z=2)
s3d.cut(plate, s3d.at(s3d.box("SlotCutter", SLOT_WIDTH, SLOT_HEIGHT, THICKNESS + 2), z=7))
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_DEPTH), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING).move(x=-7.5), z=0)
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_X_COUNT, HOLE_Y_COUNT, HOLE_X_SPACING, HOLE_Y_SPACING).move(z=2))