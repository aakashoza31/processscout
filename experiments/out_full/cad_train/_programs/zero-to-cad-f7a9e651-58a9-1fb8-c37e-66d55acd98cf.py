import sand3d as s3d

SHAFT_DIA = 30
COLLAR_OD = 70
COLLAR_LEN = 20
RING_OD = 80
RING_LEN = 5
WALL_THK = 3
KEYWAY_W = 10
CHAMFER_DIST = 1

part = s3d.revolve("Part", [(SHAFT_DIA / 2, 0), (SHAFT_DIA / 2 + WALL_THK, 0), (SHAFT_DIA / 2 + WALL_THK, COLLAR_LEN), (RING_OD / 2, COLLAR_LEN), (RING_OD / 2, COLLAR_LEN + RING_LEN), (SHAFT_DIA / 2, COLLAR_LEN + RING_LEN)])
part = s3d.transform(part, y=-(COLLAR_LEN + RING_LEN) / 2, z=RING_OD / 2, rx=-90)
keyway = s3d.box("KeywayCutter", KEYWAY_W, WALL_THK, COLLAR_LEN + RING_LEN)
keyway = s3d.at(keyway, x=WALL_THK / 2, y=SHAFT_DIA / 2 + WALL_THK / 2, z=(COLLAR_LEN + RING_LEN) / 2)
keyway = s3d.transform(keyway, y=-(COLLAR_LEN + RING_LEN) / 2, z=RING_OD / 2, rx=-90)
s3d.cut(part, keyway)
s3d.chamfer(part, CHAMFER_DIST, angle=30)