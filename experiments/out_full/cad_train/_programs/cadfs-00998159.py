import sand3d as s3d

WIDTH = 80.0
HEIGHT = 80.0
BLOCK_DEPTH = 100.0
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 20.0
CHAMFER_WIDTH = 2.0
X_MIN = -39.69
Y_MIN = -37.93

block = s3d.box("Block", WIDTH, HEIGHT, BLOCK_DEPTH)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT - CHAMFER_WIDTH), y=0, z=BLOCK_DEPTH)
taper = s3d.at(s3d.extrude("Boss chamfer", s3d.circle(2 * BOSS_RADIUS), CHAMFER_WIDTH, taper=45), y=0, z=BLOCK_DEPTH + BOSS_HEIGHT - CHAMFER_WIDTH)
s3d.join(block, boss, taper)