import sand3d as s3d

BLOCK_WIDTH = 60.0
BLOCK_DEPTH = 30.0
BLOCK_HEIGHT = 25.0
TOP_SCALE = 0.6
NOTCH_RADIUS = 5.0
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 15.0
EDGE_CHAMFER = 1.0

TOP_WIDTH = BLOCK_WIDTH * TOP_SCALE
TOP_DEPTH = BLOCK_DEPTH * TOP_SCALE
bottom = s3d.poly([(-BLOCK_WIDTH / 2, -BLOCK_DEPTH / 2), (BLOCK_WIDTH / 2, -BLOCK_DEPTH / 2), (BLOCK_WIDTH / 2, BLOCK_DEPTH / 2), (NOTCH_RADIUS, BLOCK_DEPTH / 2), s3d.arc(center=(0, BLOCK_DEPTH / 2 - NOTCH_RADIUS), r=NOTCH_RADIUS, start=90, end=270), (-BLOCK_WIDTH / 2, BLOCK_DEPTH / 2)])
top = s3d.rect(TOP_WIDTH, TOP_DEPTH)
body = s3d.loft("LoftedBody", s3d.at(bottom, z=0), s3d.at(top, z=BLOCK_HEIGHT))
boss = s3d.at(s3d.cylinder("CentralBoss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BLOCK_HEIGHT / 2)
s3d.join(body, boss)
s3d.chamfer(body, EDGE_CHAMFER, angle=30)