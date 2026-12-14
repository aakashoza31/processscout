import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 20.0
CHAMFER_DIST = 2.0
HOLE_DIAMETER = 5.0
HOLE_ROWS = 2
HOLE_COLS = 4
MARGIN_X = 10.0
MARGIN_Y = 10.0
HOLE_DEPTH = 12.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 10.0
RIB_OFFSET = 5.0
SLOT_LENGTH = 25.0
SLOT_WIDTH = 8.0

base = s3d.extrude("base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), BLOCK_HEIGHT)
s3d.cut(base, s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BLOCK_HEIGHT + 2 * CHAMFER_DIST), z=-CHAMFER_DIST))
s3d.chamfer(base, CHAMFER_DIST, edges="side")
rib_length = BLOCK_LENGTH - 2 * RIB_OFFSET
ribs = [s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, rib_length), RIB_HEIGHT), x=x, z=BLOCK_HEIGHT) for x in (-BLOCK_LENGTH / 2 + RIB_OFFSET + RIB_WIDTH / 2, BLOCK_LENGTH / 2 - RIB_OFFSET - RIB_WIDTH / 2)]
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COLS, HOLE_ROWS, (BLOCK_LENGTH - 2 * MARGIN_X) / (HOLE_COLS - 1), (BLOCK_WIDTH - 2 * MARGIN_Y) / (HOLE_ROWS - 1), on=s3d.Frame((0, BLOCK_WIDTH / 2, BLOCK_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1))))