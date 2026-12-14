import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_THICKNESS = 20.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 10.0
POCKET_DEPTH = 8.0
SEAT_HEIGHT = 12.0
SEAT_RADIUS_TOP = 12.0
SEAT_RADIUS_BOTTOM = 6.0
HOLE_DIAMETER = 6.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 15.0
EDGE_CHAMFER = 1.0
SEAT_CHAMFER = 0.5
RIB_HEIGHT = 5.0
RIB_WIDTH = 8.0
RIB_THICKNESS = 4.0
CSK_ANGLE = 82.0
CSK_DEPTH = 4.0

base = s3d.box("Base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_THICKNESS)
s3d.chamfer(base, EDGE_CHAMFER, angle=45)
s3d.pocket(base, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=base.face("top").move(x=-BLOCK_LENGTH / 4))
seat_lower = s3d.cone("Seat lower cutter", SEAT_RADIUS_TOP * 2, SEAT_HEIGHT - SEAT_CHAMFER, d2=SEAT_RADIUS_BOTTOM * 2)
seat_lower = s3d.at(seat_lower, z=BLOCK_THICKNESS - (SEAT_HEIGHT - SEAT_CHAMFER))
s3d.cut(base, seat_lower)
seat_mouth = s3d.cone("Seat mouth cutter", (SEAT_RADIUS_TOP + SEAT_CHAMFER) * 2, SEAT_CHAMFER + BLOCK_THICKNESS / 10, d2=SEAT_RADIUS_TOP * 2)
seat_mouth = s3d.at(seat_mouth, z=BLOCK_THICKNESS - SEAT_CHAMFER)
s3d.cut(base, seat_mouth)
s3d.hole(base, HOLE_DIAMETER, cbore=(HOLE_DIAMETER + 2 * CSK_DEPTH, CSK_DEPTH), on=s3d.grid(3, 2, HOLE_SPACING_X, HOLE_SPACING_Y))
ribs = s3d.at(s3d.box("Bottom rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(2, 1, BLOCK_LENGTH / 2), z=-RIB_HEIGHT)
s3d.join(base, ribs)
