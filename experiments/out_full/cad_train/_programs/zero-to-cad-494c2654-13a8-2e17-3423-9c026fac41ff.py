import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 40.0
CHANNEL_LENGTH = 100.0
WALL_THICKNESS = 2.0
INNER_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
HOLE_DIAMETER = 4.0
HEAD_DIAMETER = 7.0
COUNTERBORE_DEPTH = 2.5
HOLE_PITCH_X = 12.0
HOLE_PITCH_Y = 15.0
NUM_COLS = 4
NUM_ROWS = 2
CHAMFER_DIST = 0.5

channel = s3d.extrude("channel", s3d.poly([
    (-OUTER_WIDTH / 2, 0), (OUTER_WIDTH / 2, 0),
    (OUTER_WIDTH / 2, OUTER_HEIGHT), (INNER_WIDTH / 2, OUTER_HEIGHT),
    (INNER_WIDTH / 2, WALL_THICKNESS), (-INNER_WIDTH / 2, WALL_THICKNESS),
    (-INNER_WIDTH / 2, OUTER_HEIGHT), (-OUTER_WIDTH / 2, OUTER_HEIGHT),
]), CHANNEL_LENGTH)
channel = s3d.at(channel, z=0)
s3d.chamfer(channel, CHAMFER_DIST, edges="side", angle=1.0)

margin_x = (INNER_WIDTH - (NUM_COLS - 1) * HOLE_PITCH_X) / 2
margin_y = (CHANNEL_LENGTH - (NUM_ROWS - 1) * HOLE_PITCH_Y) / 2
hole_frames = s3d.grid(NUM_COLS, NUM_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y).move(
    x=-INNER_WIDTH / 2 + margin_x, y=-CHANNEL_LENGTH / 2 + margin_y
).turn(rx=90)
hole_frames = hole_frames.move(y=0, z=0)
s3d.hole(channel, HOLE_DIAMETER, on=hole_frames, cbore=(HEAD_DIAMETER, COUNTERBORE_DEPTH))