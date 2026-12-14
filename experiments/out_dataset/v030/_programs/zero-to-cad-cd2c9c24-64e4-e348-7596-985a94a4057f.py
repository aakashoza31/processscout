import sand3d as s3d
import math

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 60.0
BASE_THICKNESS = 6.0
SUPPORT_THICKNESS = 8.0
SUPPORT_HEIGHT = 40.0
OPENING_RADIUS = 12.0
OPENING_CENTER_X = 0.0
OPENING_CENTER_Y = -15.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 5.0
CSK_DIAMETER = 9.0
CSK_ANGLE = 45.0
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0

support_center_y = BRACKET_WIDTH / 2 - SUPPORT_THICKNESS / 2
support_front_y = support_center_y + SUPPORT_THICKNESS / 2
hole_pattern_center_x = -(HOLE_COLS - 1) * HOLE_SPACING_X / 2
hole_pattern_center_z = BASE_THICKNESS + SUPPORT_HEIGHT / 2
csk_depth = ((CSK_DIAMETER - HOLE_DIAMETER) / 2) / math.tan(math.radians(CSK_ANGLE / 2))
cutter_extra = BASE_THICKNESS + SUPPORT_HEIGHT + SUPPORT_THICKNESS

base = s3d.at(s3d.box("bracket", BRACKET_LENGTH, BRACKET_WIDTH, BASE_THICKNESS), z=0)
support = s3d.at(s3d.box("support", BRACKET_LENGTH, SUPPORT_THICKNESS, SUPPORT_HEIGHT), y=support_center_y, z=BASE_THICKNESS)
s3d.join(base, support)
s3d.hole(base, OPENING_RADIUS * 2, on=(OPENING_CENTER_X, OPENING_CENTER_Y))

hole_frames = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=hole_pattern_center_x, z=hole_pattern_center_z)
s3d.hole(base, HOLE_DIAMETER, depth=cutter_extra, csk=(CSK_DIAMETER, CSK_ANGLE), on=hole_frames)
s3d.chamfer(base, CHAMFER_SIZE, edges="side", angle=89)
