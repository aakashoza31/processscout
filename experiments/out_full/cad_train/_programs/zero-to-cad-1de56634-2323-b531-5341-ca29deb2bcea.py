import sand3d as s3d
OUTER_LEN = 100.0
OUTER_SIZE = 80.0
WALL_T = 4.0
FILLET_R = 5.0
CHAMFER_D = 2.0
BOSS_W = 40.0
BOSS_H = 30.0
CHANNEL_W = 12.0
CHANNEL_H = 20.0
CHANNEL_OFFSET = 20.0

inner_len = OUTER_LEN - 2 * WALL_T
inner_size = OUTER_SIZE - 2 * WALL_T
channel_depth = OUTER_SIZE - 2 * WALL_T
channel_x = -OUTER_LEN / 2 + CHANNEL_OFFSET + CHANNEL_W / 2
channel_z = OUTER_SIZE - WALL_T - CHANNEL_H / 2

result = s3d.at(s3d.box("Result", OUTER_LEN, OUTER_SIZE, OUTER_SIZE), z=0)
s3d.fillet(result, FILLET_R, edges="top")
cavity = s3d.at(s3d.box("Cavity", inner_len, inner_size, OUTER_SIZE - 2 * WALL_T), z=WALL_T)
s3d.cut(result, cavity)
boss = s3d.at(s3d.box("Boss", BOSS_W, OUTER_LEN, BOSS_H), z=WALL_T)
s3d.join(result, boss)
channel = s3d.at(s3d.box("ChannelCutter", CHANNEL_W, channel_depth + WALL_T, CHANNEL_H), x=channel_x, y=OUTER_SIZE / 2 - channel_depth / 2 + WALL_T / 2, z=channel_z - CHANNEL_H / 2)
s3d.cut(result, channel)