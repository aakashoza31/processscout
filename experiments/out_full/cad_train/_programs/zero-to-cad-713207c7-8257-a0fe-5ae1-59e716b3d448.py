import sand3d as s3d
import math

PLATE_WIDTH = 100.0
PLATE_DEPTH = 80.0
PLATE_THICKNESS = 10.0
TOP_REDUCTION = 10.0
POCKET_DIA = 18.0
POCKET_DEPTH = 4.0
HOLE_DIA = 5.0
COUNTERSINK_DIA = 9.0
CSK_ANGLE = 90.0
HOLE_SPACING_X = 40.0
HOLE_SPACING_Y = 30.0
HOLE_COLS = 4
HOLE_ROWS = 2
CHAMFER_SIZE = 0.8
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
SLOT_OFFSET_Y = 20.0

top_width = PLATE_WIDTH - TOP_REDUCTION
top_depth = PLATE_DEPTH - TOP_REDUCTION
plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS, taper=math.degrees(math.atan(TOP_REDUCTION / (2 * PLATE_THICKNESS))))
s3d.pocket(plate, s3d.circle(POCKET_DIA), depth=POCKET_DEPTH, on=plate.face("top"))
frames = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y)
s3d.hole(plate, HOLE_DIA, on=frames, csk=(COUNTERSINK_DIA, CSK_ANGLE))
slot = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + PLATE_THICKNESS)
s3d.cut(plate, s3d.at(slot, y=SLOT_OFFSET_Y, z=-PLATE_THICKNESS))
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")