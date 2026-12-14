import sand3d as s3d
import math
SPACER_WIDTH = 60.0
SPACER_DEPTH = 40.0
SPACER_THICKNESS = 8.0
TOP_BAR_HEIGHT = 10.0
BOTTOM_BAR_HEIGHT = 10.0
DIAG_WIDTH = 8.0
COLLAR_GAP = 2.0
COLLAR_THICKNESS = 5.0
COLLAR_EXTRA_HEIGHT = 4.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 8.0
RIB_COUNT = 6
HOLE_DIAMETER = 4.0
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_PITCH_X = 15.0
HOLE_PITCH_Y = 15.0
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 1.2

inner_radius = SPACER_WIDTH / 2 + COLLAR_GAP
outer_radius = inner_radius + COLLAR_THICKNESS
collar_height = SPACER_THICKNESS + COLLAR_EXTRA_HEIGHT
vertical_gap = SPACER_DEPTH - TOP_BAR_HEIGHT - BOTTOM_BAR_HEIGHT
horizontal_gap = SPACER_WIDTH - DIAG_WIDTH
diag_length = math.hypot(vertical_gap, horizontal_gap)
diag_angle = math.degrees(math.atan2(vertical_gap, horizontal_gap))

spacer = s3d.extrude("Spacer", s3d.rect(SPACER_WIDTH, TOP_BAR_HEIGHT), SPACER_THICKNESS)
s3d.at(spacer, y=SPACER_DEPTH / 2 - TOP_BAR_HEIGHT / 2, z=2)
bottom = s3d.extrude("Bottom bar", s3d.rect(SPACER_WIDTH, BOTTOM_BAR_HEIGHT), SPACER_THICKNESS)
s3d.at(bottom, y=-SPACER_DEPTH / 2 + BOTTOM_BAR_HEIGHT / 2, z=2)
diagonal = s3d.extrude("Diagonal bar", s3d.rect(DIAG_WIDTH, diag_length), SPACER_THICKNESS)
s3d.at(diagonal, y=0, z=2, rz=diag_angle)
s3d.join(spacer, bottom, diagonal)
collar = s3d.tube("Collar", 2 * outer_radius, 2 * inner_radius, collar_height)
s3d.join(spacer, collar)
ribs = s3d.at(s3d.box("Collar rib", RIB_WIDTH, RIB_HEIGHT, COLLAR_THICKNESS), on=s3d.ring(RIB_COUNT, inner_radius + COLLAR_THICKNESS / 2))
s3d.join(spacer, ribs)
s3d.hole(spacer, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y))