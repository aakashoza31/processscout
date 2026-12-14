import sand3d as s3d

BLOCK_OUTER_RADIUS = 35.0
BLOCK_BASE_HEIGHT = 20.0
HUB_RADIUS = 20.0
HUB_LENGTH = 30.0
BEARING_RADIUS = 12.0
BEARING_WIDTH = 15.0
KEY_WIDTH = 6.0
KEY_DEPTH = 4.0
GLOBAL_CHAMFER = 0.8
KEY_CHAMFER = 0.5

block = s3d.revolve("revolved_block", [(0, 0), (BLOCK_OUTER_RADIUS, 0), (BLOCK_OUTER_RADIUS, BLOCK_BASE_HEIGHT), (HUB_RADIUS, BLOCK_BASE_HEIGHT), (HUB_RADIUS, BLOCK_BASE_HEIGHT + HUB_LENGTH), (0, BLOCK_BASE_HEIGHT + HUB_LENGTH)])
block = s3d.transform(block, rx=-90, y=-25, z=35)
s3d.chamfer(block, GLOBAL_CHAMFER, angle=1)
bearing = s3d.at(s3d.cylinder("bearing_cutter", 2 * BEARING_RADIUS, BEARING_WIDTH), y=-25, z=35)
key = s3d.at(s3d.box("key_box", KEY_DEPTH, KEY_WIDTH, HUB_LENGTH), x=HUB_RADIUS - KEY_DEPTH / 2, y=-25, z=70)
s3d.chamfer(key, KEY_CHAMFER, angle=1)
s3d.cut(block, bearing, key)