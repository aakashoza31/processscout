import sand3d as s3d

BLOCK_LENGTH = 80
BLOCK_WIDTH = 60
BLOCK_HEIGHT = 15
WALL_THICKNESS = 2
CHAMFER_DISTANCE = 0.5
RIB_THICKNESS = 4
RIB_WIDTH = 6
RIB_HEIGHT = 10
RIB_SPACING = 12
RIB_REPEAT = 3
INSERT_DIAMETER = 5.5
INSERT_DEPTH = 10
NUM_COLS = 3
NUM_ROWS = 4
INSERT_SPACING_X = 20
INSERT_SPACING_Y = 15

result = s3d.box("result", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(result, CHAMFER_DISTANCE)
rib_pitch = RIB_SPACING + RIB_WIDTH
x_side = s3d.Frame((BLOCK_LENGTH / 2 + RIB_THICKNESS / 2, 0, 0))
x_side_other = s3d.Frame((-BLOCK_LENGTH / 2 - RIB_THICKNESS / 2, 0, 0))
y_side = s3d.Frame((0, BLOCK_WIDTH / 2 + RIB_THICKNESS / 2, 0))
y_side_other = s3d.Frame((0, -BLOCK_WIDTH / 2 - RIB_THICKNESS / 2, 0))
rib_x = s3d.at(s3d.box("rib_x", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(RIB_REPEAT, 1, 0, rib_pitch, on=x_side), z=(BLOCK_HEIGHT - RIB_HEIGHT) / 2)
rib_x_other = s3d.at(s3d.box("rib_x_other", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(RIB_REPEAT, 1, 0, rib_pitch, on=x_side_other), z=(BLOCK_HEIGHT - RIB_HEIGHT) / 2)
rib_y = s3d.at(s3d.box("rib_y", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(RIB_REPEAT, 1, rib_pitch, 0, on=y_side), z=(BLOCK_HEIGHT - RIB_HEIGHT) / 2)
rib_y_other = s3d.at(s3d.box("rib_y_other", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(RIB_REPEAT, 1, rib_pitch, 0, on=y_side_other), z=(BLOCK_HEIGHT - RIB_HEIGHT) / 2)
s3d.join(result, rib_x, rib_x_other, rib_y, rib_y_other)
hole_frames = s3d.grid(NUM_COLS, NUM_ROWS, INSERT_SPACING_X, INSERT_SPACING_Y).move(z=BLOCK_HEIGHT)
hole_frames = [frame for frame in hole_frames if not (abs(frame.origin[0]) < 0.01 and abs(frame.origin[1] - INSERT_SPACING_Y / 2) < 0.01)]
s3d.hole(result, INSERT_DIAMETER, depth=INSERT_DEPTH, on=hole_frames)