import sand3d as s3d

CHANNEL_L = 100.0
CHANNEL_W = 50.0
CHANNEL_H = 30.0
WALL_T = 3.0
GROOVE_DEPTH = 4.0
GROOVE_WIDTH = 6.0
CHAMFER_SIZE = 1.5

body = s3d.extrude("Channel", s3d.poly([(-CHANNEL_L / 2, -CHANNEL_W / 2), (CHANNEL_L / 2 - CHAMFER_SIZE, -CHANNEL_W / 2), (CHANNEL_L / 2, -CHANNEL_W / 2 + CHAMFER_SIZE), (CHANNEL_L / 2, CHANNEL_W / 2 - CHAMFER_SIZE), (CHANNEL_L / 2 - CHAMFER_SIZE, CHANNEL_W / 2), (-CHANNEL_L / 2, CHANNEL_W / 2)]), CHANNEL_H)
s3d.pocket(body, s3d.rect(CHANNEL_W - 2 * WALL_T, CHANNEL_H - WALL_T), depth=CHANNEL_H - WALL_T, on=body.face("top"))
groove = s3d.box("Bottom groove cutter", CHANNEL_L - 2 * WALL_T, GROOVE_WIDTH, GROOVE_DEPTH)
s3d.at(groove, z=-WALL_T)
s3d.cut(body, groove)