import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 30.0
TOP_FILLET_RADIUS = 5.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 8.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 15.0
STUB_OUTER_DIAMETER = 12.0
STUB_INNER_DIAMETER = 10.0
STUB_LENGTH = 20.0
STUB_OFFSET_FROM_SIDE = 10.0
CHAMFER_DISTANCE = 1.0

block = s3d.box("Block", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.fillet(block, TOP_FILLET_RADIUS, edges="top")
stub_center_offset = -BLOCK_LENGTH / 2 + STUB_OFFSET_FROM_SIDE + STUB_OUTER_DIAMETER / 2
s3d.pocket(block, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH - BOSS_HEIGHT - TOP_FILLET_RADIUS / 2, on=s3d.Frame((0, 0, BLOCK_HEIGHT)))

def stub(x_offset, sign_y):
    part = s3d.tube("Stub", STUB_OUTER_DIAMETER, STUB_INNER_DIAMETER, STUB_LENGTH)
    return s3d.at(part, x=x_offset, y=sign_y * BLOCK_WIDTH / 2)

s3d.join(block, [stub(stub_center_offset, 1), stub(stub_center_offset, -1)])