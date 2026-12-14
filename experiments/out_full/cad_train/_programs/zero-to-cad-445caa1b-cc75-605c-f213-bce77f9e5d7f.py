import sand3d as s3d

BLOCK_LENGTH = 60.0
BLOCK_WIDTH = 40.0
BLOCK_THICKNESS = 12.0
FLANGE_DIAMETER = 30.0
FLANGE_RADIUS = FLANGE_DIAMETER / 2.0
FLANGE_HEIGHT = 6.0
M4_HOLE_RADIUS = 2.0
M4_CBORE_OUTER = 3.5
M4_CBORE_DEPTH = 2.5
HOLE_OFFSET = 10.0
FILLET_RADIUS = 1.0
CHAMFER_SIZE = 0.5
RIB_HEIGHT = 4.0
RIB_LENGTH = BLOCK_LENGTH * 0.4
RIB_WIDTH = BLOCK_WIDTH * 0.2
SLOT_WIDTH = 5.0
SLOT_LENGTH = FLANGE_DIAMETER * 0.8

base = s3d.at(s3d.box("Base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_THICKNESS), z=4)
s3d.fillet(base, FILLET_RADIUS, edges="all")
hole_frames = s3d.grid(2, 2, BLOCK_LENGTH - 2 * HOLE_OFFSET, BLOCK_WIDTH - 2 * HOLE_OFFSET)
s3d.hole(base, M4_HOLE_RADIUS * 2, cbore=(M4_CBORE_OUTER * 2, M4_CBORE_DEPTH), on=hole_frames)
flange = s3d.at(s3d.cylinder("Flange", FLANGE_DIAMETER, FLANGE_HEIGHT), z=16)
s3d.chamfer(flange, CHAMFER_SIZE, edges="all")
s3d.join(base, flange)
slot = s3d.at(s3d.box("Key slot", SLOT_WIDTH, SLOT_LENGTH, FLANGE_HEIGHT + CHAMFER_SIZE), z=18.25)
s3d.cut(base, slot)
rib = s3d.at(s3d.box("Bottom rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=0)
s3d.join(base, rib)