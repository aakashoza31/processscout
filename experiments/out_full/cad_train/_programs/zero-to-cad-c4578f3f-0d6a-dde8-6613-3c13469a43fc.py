import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 20.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_SPACING = 12.0
KEYWAY_WIDTH = 8.0
KEYWAY_DEPTH = 10.0
KEYWAY_LENGTH = 50.0
BLIND_HOLE_DIA = 5.0
BLIND_HOLE_DEPTH = 12.0
NUM_BLIND_HOLES = 4
CHAMFER_SIZE = 1.0

base = s3d.extrude("BaseBlock", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, chamfer=CHAMFER_SIZE), BLOCK_HEIGHT)
rib_count = 3
rib_pitch = RIB_WIDTH + RIB_SPACING
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, BLOCK_WIDTH - 2 * CHAMFER_SIZE, RIB_HEIGHT), on=s3d.grid(rib_count, 1, rib_pitch).move(x=-CHAMFER_SIZE), z=BLOCK_HEIGHT - RIB_HEIGHT)
s3d.join(base, ribs)
keyway = s3d.box("KeywayCutter", KEYWAY_LENGTH, KEYWAY_DEPTH, KEYWAY_WIDTH)
keyway = s3d.at(keyway, y=-BLOCK_WIDTH / 2 + KEYWAY_DEPTH / 2, z=(BLOCK_HEIGHT - KEYWAY_WIDTH) / 2)
s3d.cut(base, keyway)
s3d.hole(base, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=s3d.grid(NUM_BLIND_HOLES, 1, BLOCK_LENGTH / (NUM_BLIND_HOLES + 1)))