import sand3d as s3d
import math

ARM_LENGTH = 35.0
BAR_THICKNESS = 10.0
KNURL_RADIUS = 1.0
KNURL_HEIGHT = 2.0
KNURL_ROWS = 3
KNURL_COLS = 3
CLEARANCE_HOLE_DIA = 4.0
CLEARANCE_HOLE_SPACING = 15.0
CHAMFER_SIZE = 0.5

HALF = BAR_THICKNESS / 2
EXTENT = ARM_LENGTH + HALF
part = s3d.extrude("cross", s3d.poly([(-HALF, -EXTENT), (HALF, -EXTENT), (HALF, -HALF), (EXTENT, -HALF), (EXTENT, HALF), (HALF, HALF), (HALF, EXTENT), (-HALF, EXTENT), (-HALF, HALF), (-EXTENT, HALF), (-EXTENT, -HALF), (-HALF, -HALF)], chamfer=CHAMFER_SIZE), BAR_THICKNESS)
knurls_top = s3d.at(s3d.cylinder("top knurls", KNURL_RADIUS * 2, KNURL_HEIGHT), on=s3d.grid(KNURL_COLS, KNURL_ROWS, BAR_THICKNESS / (KNURL_COLS + 1), BAR_THICKNESS / (KNURL_ROWS + 1)), z=BAR_THICKNESS)
knurls_bottom = s3d.at(s3d.cylinder("bottom knurls", KNURL_RADIUS * 2, KNURL_HEIGHT), on=s3d.grid(KNURL_COLS, KNURL_ROWS, BAR_THICKNESS / (KNURL_COLS + 1), BAR_THICKNESS / (KNURL_ROWS + 1)), z=-KNURL_HEIGHT)
part = s3d.join(part, knurls_top, knurls_bottom)

s3d.hole(part, CLEARANCE_HOLE_DIA, on=[s3d.Frame((x, 0, BAR_THICKNESS / 2 + z), (0, 1, 0)) for x, z in [(-10, -2.5), (-10, 2.5), (5, -2.5), (5, 2.5)]])
s3d.hole(part, CLEARANCE_HOLE_DIA, on=[s3d.Frame((0, y, BAR_THICKNESS / 2 + z), (1, 0, 0)) for y, z in [(-10, -2.5), (-10, 2.5), (5, -2.5), (5, 2.5)]])