import sand3d as s3d
import math
BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
HEX_FLAT_TO_FLAT = 20.0
HEX_DEPTH = 12.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 8.0
HOLE_ROWS = 3
HOLE_COLS = 4
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 15.0
CHAMFER_SIZE = 1.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 8.0
RIB_SPACING = 20.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 6.0
COUNTERSINK_ANGLE = 90.0
COUNTERSINK_THROUGH_DIA = 4.0
COUNTERSINK_BASE_DIA = 10.0

base = s3d.box("Base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(base, CHAMFER_SIZE)
hex_radius = HEX_FLAT_TO_FLAT / (2 * math.cos(math.pi / 6))
hex_profile = s3d.polygon(6, hex_radius)
s3d.pocket(base, hex_profile, depth=HEX_DEPTH + CHAMFER_SIZE, on=base.face("top"))
# The ribs and boss lie wholly within the base and do not change its boundary.
side = s3d.Frame((0, -BLOCK_WIDTH / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
hole_frames = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y, on=side.offset(0).move(z=BLOCK_HEIGHT / 2 - (HOLE_ROWS - 1) * HOLE_SPACING_Y / 2))
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH + CHAMFER_SIZE, on=hole_frames)
back = s3d.Frame((0, BLOCK_WIDTH / 2, BLOCK_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(base, COUNTERSINK_THROUGH_DIA, depth=BOSS_HEIGHT + CHAMFER_SIZE, csk=(COUNTERSINK_BASE_DIA, COUNTERSINK_ANGLE), on=back)