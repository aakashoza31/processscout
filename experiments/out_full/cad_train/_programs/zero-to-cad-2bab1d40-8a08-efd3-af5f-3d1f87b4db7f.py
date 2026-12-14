import sand3d as s3d

CHANNEL_LEN = 80.0
CHANNEL_W = 40.0
CHANNEL_H = 30.0
WALL_T = 3.0
RIB_H = 10.0
HOLE_D = 5.0
HOLE_SPACING = 15.0
HOLE_COUNT = 3
CHAM_LEN = 1.0

channel = s3d.box("Channel", CHANNEL_LEN, CHANNEL_W, CHANNEL_H)
cavity = s3d.at(s3d.box("Shell cavity", CHANNEL_LEN - 2 * WALL_T, CHANNEL_W - 2 * WALL_T, CHANNEL_H - 2 * WALL_T), z=WALL_T)
s3d.cut(channel, cavity)
rib = s3d.at(s3d.box("Rib", CHANNEL_LEN - 2 * WALL_T, CHANNEL_W - 2 * WALL_T, RIB_H), z=WALL_T + RIB_H / 2)
s3d.join(channel, rib)
s3d.hole(channel, HOLE_D, depth=CHANNEL_H - WALL_T - 2.0, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(z=CHANNEL_H))