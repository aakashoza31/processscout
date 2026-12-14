import sand3d as s3d
import math

CASE_LENGTH = 80.0
CASE_WIDTH = 60.0
CASE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
BASE_HEIGHT = 8.0
GROOVE_DEPTH = 1.5
GROOVE_MARGIN = 4.0
INTERIOR_FILLET_RADIUS = 1.0
COUNTERSINK_DIAMETER = 3.0
COUNTERSINK_DEPTH = 2.5
COUNTERSINK_ANGLE = 82
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0

inner_length = CASE_LENGTH - 2 * WALL_THICKNESS
inner_width = CASE_WIDTH - 2 * WALL_THICKNESS
cutter_clearance = WALL_THICKNESS
cavity_height = CASE_HEIGHT - BASE_HEIGHT + cutter_clearance
groove_length = inner_length - 2 * GROOVE_MARGIN
groove_width = inner_width - 2 * GROOVE_MARGIN
hole_wall_clearance = WALL_THICKNESS * 2
hole_axis_depth = WALL_THICKNESS + hole_wall_clearance

case = s3d.box("Parametric case", CASE_LENGTH, CASE_WIDTH, CASE_HEIGHT)
cavity = s3d.at(s3d.box("Interior cavity", inner_length, inner_width, cavity_height), z=BASE_HEIGHT)
s3d.cut(case, cavity)
s3d.fillet(case, INTERIOR_FILLET_RADIUS, edges="side")
groove = s3d.at(s3d.box("Base groove", groove_length, groove_width, GROOVE_DEPTH + cutter_clearance), z=BASE_HEIGHT - GROOVE_DEPTH)
s3d.cut(case, groove)
holes = s3d.ring(1, 0)
frames = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y, on=s3d.Frame((CASE_LENGTH / 2, 0, CASE_HEIGHT / 2 - HOLE_SPACING_Y / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(case, COUNTERSINK_DIAMETER, depth=hole_axis_depth, csk=(COUNTERSINK_DIAMETER + COUNTERSINK_DEPTH, COUNTERSINK_ANGLE), on=frames)
