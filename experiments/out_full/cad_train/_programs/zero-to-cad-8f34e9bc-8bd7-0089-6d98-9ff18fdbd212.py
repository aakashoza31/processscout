import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_HEIGHT = 40.0
CHANNEL_WIDTH = 20.0
WALL_THICKNESS = 1.2
TRI_BASE_OFFSET = 10.0
TRI_HEIGHT = 20.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 3.2
HOLE_COLS = 3
HOLE_ROWS = 2
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0

footprint = s3d.poly([
    (0, 0),
    (TRI_BASE_OFFSET, 0),
    (CHANNEL_LENGTH / 2, TRI_HEIGHT),
    (CHANNEL_LENGTH - TRI_BASE_OFFSET, 0),
    (CHANNEL_LENGTH, 0),
    (CHANNEL_LENGTH, CHANNEL_HEIGHT),
    (0, CHANNEL_HEIGHT),
])
channel = s3d.extrude("channel", footprint, CHANNEL_WIDTH)
cavity = s3d.extrude("cavity", s3d.offset(footprint, -WALL_THICKNESS), CHANNEL_WIDTH + WALL_THICKNESS * 2)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(channel, cavity)
s3d.hole(channel, HOLE_DIAMETER, depth=CHANNEL_WIDTH, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=CHANNEL_LENGTH / 2, y=CHANNEL_HEIGHT / 2))
s3d.chamfer(channel, CHAMFER_DISTANCE, angle=30)