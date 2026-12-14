import sand3d as s3d

BLOCK_LENGTH = 60.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 30.0
CHAMFER_SIZE = 2.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 8.0
CLEARANCE_HOLE_DIA = 10.0
KNURL_SPACING = 8.0
KNURL_WIDTH = 4.0
KNURL_DEPTH = 2.0
KNURL_ROWS = 4
KNURL_COLS = 4

result = s3d.box("Result", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(result, CHAMFER_SIZE, angle=45)
s3d.pocket(result, s3d.rect(POCKET_WIDTH, POCKET_WIDTH), depth=POCKET_DEPTH)
s3d.hole(result, CLEARANCE_HOLE_DIA)

x_face = s3d.Frame((BLOCK_LENGTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
x_pattern = s3d.grid(KNURL_COLS, KNURL_ROWS, KNURL_SPACING, KNURL_SPACING, on=x_face)
s3d.pocket(result, s3d.rect(KNURL_WIDTH, KNURL_WIDTH), depth=KNURL_DEPTH + CHAMFER_SIZE / 2, on=x_pattern)

y_face = s3d.Frame((0, BLOCK_WIDTH / 2, 0), normal=(0, 1, 0), up=(0, 0, 1))
y_pattern = s3d.grid(KNURL_COLS, KNURL_ROWS, KNURL_SPACING, KNURL_SPACING, on=y_face)
s3d.pocket(result, s3d.rect(KNURL_WIDTH, KNURL_WIDTH), depth=KNURL_DEPTH + CHAMFER_SIZE / 2, on=y_pattern)