import sand3d as s3d
import math

GUIDE_LENGTH = 80.0
GUIDE_BASE_WIDTH = 20.0
GUIDE_TOP_WIDTH = 10.0
GUIDE_HEIGHT = 30.0
SLOT_RADIUS = 3.0
HOLE_DIAMETER = 3.0
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 12.0
HOLE_ROWS = 2
HOLE_COLUMNS = 3
CHAMFER_DISTANCE = 0.8

base = s3d.at(s3d.rect(GUIDE_BASE_WIDTH, GUIDE_HEIGHT), z=0)
top = s3d.at(s3d.rect(GUIDE_TOP_WIDTH, GUIDE_HEIGHT), z=GUIDE_LENGTH)
body = s3d.loft("Guide", base, top)
slot_x = GUIDE_BASE_WIDTH / 2 - SLOT_RADIUS - GUIDE_BASE_WIDTH * 0.025
slot = s3d.at(s3d.cylinder("slot cutter", SLOT_RADIUS * 2, GUIDE_LENGTH * 1.1), x=slot_x, z=-GUIDE_LENGTH * 0.05)
s3d.cut(body, slot)
hole_slope = (GUIDE_BASE_WIDTH - GUIDE_TOP_WIDTH) / (2 * GUIDE_LENGTH)
normal = (1, 0, hole_slope)
face = s3d.Frame((GUIDE_BASE_WIDTH / 4 + GUIDE_TOP_WIDTH / 4, 0, GUIDE_LENGTH / 2), normal=normal, up=(0, 0, 1))
frames = s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y, on=face)
s3d.hole(body, HOLE_DIAMETER, on=frames, depth=GUIDE_BASE_WIDTH + GUIDE_LENGTH * 0.1)
