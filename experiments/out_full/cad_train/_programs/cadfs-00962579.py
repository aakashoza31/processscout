import sand3d as s3d

CYLINDER_RADIUS = 12.7
CYLINDER_BORE_RADIUS = 3.175
CYLINDER_LENGTH = 25.4
BLOCK_WIDTH = 2 * 13.335
BLOCK_DEPTH = 25.4
BLOCK_BORE_RADIUS = 6.35
SLOT_HEIGHT = 2 * 6.604
SLOT_DEPTH = 19.05
EDGE_RADIUS = 0.508
CORNER_RADIUS = 6.35

boss = s3d.cylinder("Part", 2 * CYLINDER_RADIUS, CYLINDER_LENGTH)
s3d.at(boss, z=BLOCK_DEPTH / 2)
s3d.hole(boss, 2 * CYLINDER_BORE_RADIUS)
block = s3d.box("Block", BLOCK_WIDTH, BLOCK_WIDTH, BLOCK_DEPTH)
s3d.hole(block, 2 * BLOCK_BORE_RADIUS)
slot = s3d.box("Jaw opening", BLOCK_WIDTH + 2, SLOT_HEIGHT, SLOT_DEPTH)
s3d.cut(block, slot)
s3d.join(boss, block)
s3d.fillet(boss, EDGE_RADIUS)
