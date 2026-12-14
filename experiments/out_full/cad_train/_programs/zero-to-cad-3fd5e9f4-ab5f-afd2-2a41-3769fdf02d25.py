import sand3d as s3d

HUB_RADIUS = 30
HUB_LENGTH = 20
RIM_OUTER_RADIUS = 45
KEYWAY_WIDTH = 8
KEYWAY_DEPTH = 6
KEYWAY_LENGTH = HUB_LENGTH
GROOVE_DEPTH = 5
GROOVE_WIDTH = 10

pulley = s3d.cylinder("Pulley", RIM_OUTER_RADIUS * 2, HUB_LENGTH)
keyway_cutter = s3d.box("KeywayCutter", KEYWAY_DEPTH, KEYWAY_WIDTH, KEYWAY_LENGTH)
keyway_cutter = s3d.at(keyway_cutter, x=HUB_RADIUS - KEYWAY_DEPTH / 2, z=0)
s3d.cut(pulley, keyway_cutter)