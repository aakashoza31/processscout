import sand3d as s3d

BLOCK_LENGTH = 80
BLOCK_WIDTH = 50
BLOCK_HEIGHT = 20
RAIL_HEIGHT = 6
RAIL_WIDTH = 12
RAIL_MARGIN = 5
HOLE_DIAMETER = 4
HOLE_SPACING_X = 14
HOLE_SPACING_Y = 14
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_DEPTH = 12
CHAMFER_SIZE = 1.5

base = s3d.box("base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
rail = s3d.box("rail", BLOCK_LENGTH - 2 * RAIL_MARGIN, RAIL_WIDTH, RAIL_HEIGHT)
s3d.chamfer(rail, CHAMFER_SIZE, edges="top", angle=45)
rail = s3d.at(rail, z=BLOCK_HEIGHT)
s3d.join(base, rail)
hole_face = s3d.Frame((0, BLOCK_WIDTH / 2, HOLE_SPACING_Y / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COLS, 1, HOLE_SPACING_X, on=hole_face))