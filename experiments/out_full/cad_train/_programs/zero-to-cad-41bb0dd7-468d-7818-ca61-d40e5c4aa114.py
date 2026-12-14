import sand3d as s3d
import math
PLATE_LEN = 100
PLATE_WID = 80
PLATE_THK = 8
DRAFT_DEG = 5
POCKET_RAD = 15
POCKET_DEPTH = 4
RIB_MARGIN = 10
RIB_COUNT_X = 4
RIB_COUNT_Y = 3
RIB_WIDTH = 6
RIB_HEIGHT = 4
HOLE_DIA = 5
CSK_ANGLE = 82
HOLE_GRID_ROWS = 4
HOLE_GRID_COLS = 5
HOLE_MARGIN = 10
CHAMFER_DIST = 1
DRAFT_OFFSET = PLATE_THK * math.tan(math.radians(DRAFT_DEG))
plate = s3d.extrude("Plate", s3d.rect(PLATE_LEN - 2 * DRAFT_OFFSET, PLATE_WID - 2 * DRAFT_OFFSET), PLATE_THK + CHAMFER_DIST, taper=-DRAFT_DEG)
plate = s3d.at(plate, z=0)
s3d.pocket(plate, s3d.circle(POCKET_RAD * 2), depth=POCKET_DEPTH, on=plate.face("top"))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(RIB_COUNT_X, RIB_COUNT_Y, (PLATE_LEN - 2 * RIB_MARGIN) / (RIB_COUNT_X - 1), (PLATE_WID - 2 * RIB_MARGIN) / (RIB_COUNT_Y - 1)), z=PLATE_THK + CHAMFER_DIST)
s3d.join(plate, ribs)
holes = s3d.grid(HOLE_GRID_COLS, HOLE_GRID_ROWS, (PLATE_LEN - 2 * HOLE_MARGIN) / (HOLE_GRID_COLS - 1), (PLATE_WID - 2 * HOLE_MARGIN) / (HOLE_GRID_ROWS - 1)).move(z=PLATE_THK + CHAMFER_DIST)
s3d.hole(plate, HOLE_DIA, on=holes)