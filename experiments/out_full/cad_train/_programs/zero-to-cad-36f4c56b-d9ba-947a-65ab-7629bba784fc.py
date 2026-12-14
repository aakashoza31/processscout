import sand3d as s3d

CHANNEL_LEN = 80.0
CHANNEL_WIDTH = 40.0
THICKNESS = 4.0
WALL_T = 2.0
CHAMFER_D = 1.0
GROOVE_LEN = 60.0
GROOVE_DEPTH = WALL_T - CHAMFER_D
INNER_LEN = CHANNEL_LEN - 2 * WALL_T
INNER_WIDTH = CHANNEL_WIDTH - 2 * WALL_T

channel = s3d.extrude("channel", s3d.rect(CHANNEL_LEN, CHANNEL_WIDTH), THICKNESS)
s3d.pocket(channel, s3d.rect(INNER_LEN, INNER_WIDTH), depth=THICKNESS - WALL_T, on=channel.face("top"))
s3d.pocket(channel, s3d.rect(GROOVE_LEN, GROOVE_DEPTH), depth=GROOVE_DEPTH, on=channel.face("side"))
s3d.chamfer(channel, CHAMFER_D, edges="side")