import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
CORNER_RADIUS = 1.0
CHAMFER_SIZE = 0.5
POCKET_MARGIN = 12.0
POCKET_DEPTH = 12.0
WALL_THICKNESS = 4.0
HOLE_DIAMETER = 5.5
HOLE_PITCH_X = 20.0
HOLE_PITCH_Y = 20.0
HOLE_ROWS = 2
HOLE_COLS = 3

pocket_width = BLOCK_LENGTH - 2 * POCKET_MARGIN
pocket_depth_y = BLOCK_WIDTH - 2 * POCKET_MARGIN
plate = s3d.extrude("BaseBlock", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=CORNER_RADIUS), BLOCK_HEIGHT)
s3d.chamfer(plate, CHAMFER_SIZE, edges="bottom")
s3d.pocket(plate, s3d.rect(pocket_width, pocket_depth_y), depth=POCKET_DEPTH)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y))