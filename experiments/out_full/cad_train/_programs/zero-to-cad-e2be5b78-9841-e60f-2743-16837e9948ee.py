import sand3d as s3d
import math

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 2.0
BASE_THICKNESS = 4.0
TOP_CHAMFER = 1.0
HOLE_DIAMETER = 3.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
HOLE_ROWS = 2
HOLE_COLS = 2
RECESS_DEPTH = 5.0
RECESS_MARGIN = 5.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 1.0
CUTTER_EXTRA = 2.0
BOOLEAN_OVERLAP = 0.01

inner_length = OUTER_LENGTH - 2 * WALL_THICKNESS
inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
inner_height = OUTER_HEIGHT - BASE_THICKNESS - WALL_THICKNESS
body = s3d.box("Outer", OUTER_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
cavity = s3d.at(s3d.box("Interior", inner_length, inner_width, inner_height), z=BASE_THICKNESS)
s3d.cut(body, cavity)
s3d.chamfer(body, TOP_CHAMFER, edges="top", angle=30)
recess_length = OUTER_LENGTH - 2 * WALL_THICKNESS - 2 * RECESS_MARGIN
recess_width = OUTER_WIDTH - 2 * WALL_THICKNESS - 2 * RECESS_MARGIN
recess = s3d.at(s3d.box("Roof recess", recess_length, recess_width, RECESS_DEPTH + CUTTER_EXTRA), z=OUTER_HEIGHT - RECESS_DEPTH)
s3d.cut(body, recess)
hole_frames = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_Y, HOLE_SPACING_X, on=s3d.Frame((0, 0, OUTER_HEIGHT / 2), normal=(1, 0, 0), up=(0, 1, 0)))
s3d.hole(body, HOLE_DIAMETER, depth=OUTER_LENGTH + CUTTER_EXTRA, on=hole_frames)
rib = s3d.at(s3d.box("Internal rib", OUTER_LENGTH - 2 * WALL_THICKNESS, RIB_WIDTH, RIB_HEIGHT), z=BASE_THICKNESS + 0.5)
s3d.join(body, rib)