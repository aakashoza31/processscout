import sand3d as s3d

BLOCK_WIDTH = 70.0
BLOCK_DEPTH = 30.0
BLOCK_HEIGHT = 12.0
WALL_THICKNESS = 3.0
CAVITY_RADIUS = 8.0
CHAMFER_DISTANCE = 1.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 6.0
RIB_SPACING = 12.0
NOTCH_WIDTH = 6.0
NOTCH_DEPTH = 4.0
CLAMP_HOLE_OFFSET = 15.0
CLAMP_HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 6.5
CBORE_DEPTH = 3.0

base = s3d.box("base", BLOCK_WIDTH, BLOCK_DEPTH, BLOCK_HEIGHT)
inner = s3d.at(s3d.extrude("inner opening", s3d.rect(BLOCK_WIDTH - 2 * WALL_THICKNESS, BLOCK_DEPTH - 2 * WALL_THICKNESS), BLOCK_HEIGHT + 2), z=-1)
s3d.cut(base, inner)
notches = s3d.at(s3d.extrude("notch", s3d.rect(NOTCH_WIDTH, NOTCH_DEPTH), BLOCK_HEIGHT + 2), on=s3d.grid(2, 1, BLOCK_WIDTH - NOTCH_WIDTH), z=-1)
s3d.cut(base, notches)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, BLOCK_DEPTH - 2 * WALL_THICKNESS, RIB_HEIGHT), on=s3d.grid(2, 1, BLOCK_WIDTH - 2 * RIB_SPACING), z=BLOCK_HEIGHT - RIB_HEIGHT)
s3d.join(base, ribs)