import sand3d as s3d
import math

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
WALL_THICKNESS = 4.0
HOLE_DIAMETER = 6.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
HOLES_X = 3
HOLES_Y = 2
DOVETAIL_LENGTH = 40.0
DOVETAIL_DEPTH = 12.0
DOVETAIL_ANGLE = 60.0
CHAMFER_SIZE = 1.0
TAB_LENGTH = 15.0
TAB_WIDTH = 10.0
TAB_DEPTH = 5.0

offset = DOVETAIL_DEPTH / math.tan(math.radians(DOVETAIL_ANGLE / 2.0))
result = s3d.box("result", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.hole(result, HOLE_DIAMETER, depth=BLOCK_HEIGHT, on=s3d.grid(HOLES_X, HOLES_Y, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-(BLOCK_LENGTH / 2 - WALL_THICKNESS - HOLE_DIAMETER / 2) + HOLE_SPACING_X, y=-(BLOCK_WIDTH / 2 - WALL_THICKNESS - HOLE_DIAMETER / 2) + HOLE_SPACING_Y / 2))
groove_profile = s3d.poly([(-DOVETAIL_LENGTH / 2, BLOCK_HEIGHT / 2), (DOVETAIL_LENGTH / 2, BLOCK_HEIGHT / 2), (DOVETAIL_LENGTH / 2 - offset, BLOCK_HEIGHT / 2 + DOVETAIL_DEPTH), (-DOVETAIL_LENGTH / 2 + offset, BLOCK_HEIGHT / 2 + DOVETAIL_DEPTH)])
groove_frame = s3d.Frame((0, BLOCK_WIDTH / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
groove = s3d.extrude("groove", groove_profile, DOVETAIL_DEPTH, on=groove_frame)
s3d.cut(result, groove)
tabs = s3d.grid(2, 2, BLOCK_LENGTH - 2 * WALL_THICKNESS - TAB_LENGTH, BLOCK_WIDTH - 2 * WALL_THICKNESS - TAB_WIDTH).move(z=BLOCK_HEIGHT)
s3d.pocket(result, s3d.rect(TAB_LENGTH, TAB_WIDTH), depth=TAB_DEPTH, on=tabs)
s3d.chamfer(result, CHAMFER_SIZE, edges="all")