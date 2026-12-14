import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
STEP_LENGTH = 30.0
STEP_WIDTH = 20.0
STEP_HEIGHT1 = 8.0
STEP_HEIGHT2 = 12.0
STEP_INSET = 5.0
POCKET_LENGTH = 20.0
POCKET_WIDTH = 15.0
POCKET_DEPTH = 12.0
HOLE_DIAMETER = 5.0
HOLE_EDGE_MARGIN = 10.0
CHAMFER_DISTANCE = 1.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 4.0
RIB_SPACING = 15.0
FILLET_RADIUS = 0.5

base = s3d.box("base", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
step_base_x = PLATE_LENGTH / 2 - STEP_LENGTH / 2
step_base_y = PLATE_WIDTH / 2 - STEP_WIDTH / 2
lower = s3d.at(s3d.box("lower step", STEP_LENGTH, STEP_WIDTH, STEP_HEIGHT1), x=step_base_x, y=step_base_y)
step_top_length = STEP_LENGTH - STEP_INSET
step_top_width = STEP_WIDTH - STEP_INSET
step_top_x = step_base_x + STEP_INSET / 2
step_top_y = step_base_y + STEP_INSET / 2
upper = s3d.at(s3d.box("upper step", step_top_length, step_top_width, STEP_HEIGHT2), x=step_top_x, y=step_top_y, z=STEP_HEIGHT1)
s3d.join(base, lower, upper)

rib_length = PLATE_WIDTH - 2 * HOLE_EDGE_MARGIN
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, rib_length, RIB_THICKNESS), on=s3d.grid(5, 1, RIB_SPACING).move(x=RIB_SPACING / 3))
s3d.join(base, ribs)
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=s3d.Frame((step_top_x, step_top_y, STEP_HEIGHT1 + STEP_HEIGHT2)))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2*HOLE_EDGE_MARGIN, PLATE_WIDTH - 2*HOLE_EDGE_MARGIN))
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)