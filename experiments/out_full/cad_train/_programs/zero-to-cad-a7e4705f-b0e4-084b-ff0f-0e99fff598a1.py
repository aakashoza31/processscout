import sand3d as s3d

CHANNEL_LENGTH = 80.0
OUTER_WIDTH = 30.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 2.0
CLEARANCE_HOLE_DIA = 4.0
HOLE_SPACING = 12.0
HOLE_COUNT = 5
CHAMFER_SIZE = 0.8

channel = s3d.extrude("Channel", s3d.rect(OUTER_WIDTH, CHANNEL_LENGTH), OUTER_HEIGHT)
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(OUTER_WIDTH - 2 * WALL_THICKNESS, CHANNEL_LENGTH - 2 * WALL_THICKNESS), OUTER_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(channel, cavity)
s3d.chamfer(channel, CHAMFER_SIZE, edges="top bottom")
s3d.hole(channel, CLEARANCE_HOLE_DIA, on=s3d.grid(3, 1, HOLE_SPACING).move(z=OUTER_HEIGHT))