import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
FRAME_OUTER_LENGTH = 70.0
FRAME_OUTER_WIDTH = 45.0
FRAME_HEIGHT = 10.0
LEG_THICKNESS = 8.0
TOP_BAR_WIDTH = 20.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 3.0
HOLE_MARGIN = 6.0
CHAMFER_SIZE = 0.8

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
leg_x_left = -FRAME_OUTER_LENGTH / 2 + LEG_THICKNESS / 2
leg_x_right = FRAME_OUTER_LENGTH / 2 - LEG_THICKNESS / 2
top_bar_y = FRAME_OUTER_WIDTH / 2 - TOP_BAR_WIDTH / 2
left_leg = s3d.at(s3d.box("left_leg", LEG_THICKNESS, FRAME_OUTER_WIDTH, FRAME_HEIGHT), x=leg_x_left, z=BASE_THICKNESS)
right_leg = s3d.at(s3d.box("right_leg", LEG_THICKNESS, FRAME_OUTER_WIDTH, FRAME_HEIGHT), x=leg_x_right, z=BASE_THICKNESS)
top_bar = s3d.at(s3d.box("top_bar", FRAME_OUTER_LENGTH, TOP_BAR_WIDTH, FRAME_HEIGHT), y=top_bar_y, z=BASE_THICKNESS)
s3d.join(base, left_leg, right_leg, top_bar)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")
hole_pattern = s3d.grid(1, 3, 0, FRAME_OUTER_WIDTH / 2 - HOLE_MARGIN).move(z=BASE_THICKNESS + FRAME_HEIGHT)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH + BASE_THICKNESS, on=hole_pattern.move(x=leg_x_left))
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH + BASE_THICKNESS, on=hole_pattern.move(x=leg_x_right))