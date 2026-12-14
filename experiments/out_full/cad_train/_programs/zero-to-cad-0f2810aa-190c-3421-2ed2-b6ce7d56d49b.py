import sand3d as s3d

CHANNEL_LEN = 80.0
CHANNEL_WID = 30.0
CHANNEL_HT = 20.0
WALL_THK = 3.0
FILLET_RAD = 1.2
CHAMFER_LEN = 0.8
POCKET_LEN = 40.0
POCKET_WID = 15.0
POCKET_DEPTH = 8.0

channel = s3d.extrude("Channel", s3d.rect(CHANNEL_LEN, CHANNEL_WID, chamfer=FILLET_RAD), CHANNEL_HT)
cavity = s3d.at(s3d.box("Inner cavity cutter", CHANNEL_LEN - 2 * WALL_THK, CHANNEL_WID - 2 * WALL_THK, CHANNEL_HT + 2 * WALL_THK), z=WALL_THK)
s3d.cut(channel, cavity)
opening = s3d.at(s3d.box("Side opening cutter", CHANNEL_LEN, WALL_THK, CHANNEL_HT), y=-(CHANNEL_WID / 2 - WALL_THK / 2), z=CHANNEL_HT / 2)
s3d.cut(channel, opening)
s3d.chamfer(channel, CHAMFER_LEN, edges="all")