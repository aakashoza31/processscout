import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
L_FRAME_MARGIN = 10.0
L_FRAME_THICKNESS = 4.0
L_FRAME_HEIGHT = 8.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 6.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 8.0
CHAMFER_DIST = 0.5

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
inner_x = -BASE_LENGTH / 2 + L_FRAME_MARGIN
inner_y = -BASE_WIDTH / 2 + L_FRAME_MARGIN
horizontal_leg_len = BASE_LENGTH - 2 * L_FRAME_MARGIN
vertical_leg_len = BASE_WIDTH - 2 * L_FRAME_MARGIN
frame_profile = s3d.poly([
    (inner_x, inner_y),
    (inner_x + horizontal_leg_len, inner_y),
    (inner_x + horizontal_leg_len, inner_y + L_FRAME_THICKNESS),
    (inner_x + L_FRAME_THICKNESS, inner_y + L_FRAME_THICKNESS),
    (inner_x + L_FRAME_THICKNESS, inner_y + vertical_leg_len),
    (inner_x, inner_y + vertical_leg_len),
])
frame = s3d.at(s3d.extrude("Frame", frame_profile, L_FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, frame)
s3d.chamfer(base, CHAMFER_DIST, edges="side", angle=89.0)
