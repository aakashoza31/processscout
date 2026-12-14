import sand3d as s3d
import math

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 6.0
TAB_LENGTH = 15.0
TAB_WIDTH = 20.0
FILLET_RADIUS = 2.0
THROUGH_HOLE_DIAMETER = 4.0
MOUNTING_HOLE_DIAMETER = 6.0
COUNTERSINK_ANGLE = 90.0
LATTICE_SPACING = 8.0
LATTICE_CYLINDER_DIA = 2.0
LATTICE_MARGIN = FILLET_RADIUS + 2.0
HALF_LEN = BRACKET_LENGTH / 2.0
HALF_WID = BRACKET_WIDTH / 2.0

outline = s3d.poly([(-HALF_LEN - 7.5, -HALF_WID - 10), (HALF_LEN - 7.5, -HALF_WID - 10), (HALF_LEN - 7.5, HALF_WID - 10), (HALF_LEN + TAB_LENGTH - 7.5, HALF_WID - 10), (HALF_LEN + TAB_LENGTH - 7.5, HALF_WID + TAB_WIDTH - 10), (HALF_LEN - 7.5, HALF_WID + TAB_WIDTH - 10), (-HALF_LEN - 7.5, HALF_WID + TAB_WIDTH - 10), (-HALF_LEN - 7.5, HALF_WID - 10)])
bracket = s3d.extrude("Bracket", outline, BRACKET_THICKNESS)
s3d.fillet(bracket, FILLET_RADIUS, edges="bottom")
mount_x = HALF_LEN + TAB_LENGTH / 2.0 - 7.5
mount_y = HALF_WID + TAB_WIDTH / 2.0 - 10
s3d.hole(bracket, THROUGH_HOLE_DIAMETER, on=(-7.5, -10))
s3d.hole(bracket, MOUNTING_HOLE_DIAMETER, on=(mount_x, mount_y))
x_start = -HALF_LEN + LATTICE_MARGIN
x_end = HALF_LEN + TAB_LENGTH - LATTICE_MARGIN
y_start = -HALF_WID + LATTICE_MARGIN
y_end = HALF_WID + TAB_WIDTH - LATTICE_MARGIN
nx = int(math.floor((x_end - x_start) / LATTICE_SPACING)) + 1
ny = int(math.floor((y_end - y_start) / LATTICE_SPACING)) + 1
x_center = (x_start + x_start + (nx - 1) * LATTICE_SPACING) / 2.0 - 7.5
y_center = (y_start + y_start + (ny - 1) * LATTICE_SPACING) / 2.0 - 10
s3d.hole(bracket, LATTICE_CYLINDER_DIA, on=s3d.grid(nx, ny, LATTICE_SPACING, LATTICE_SPACING).move(x=x_center, y=y_center))