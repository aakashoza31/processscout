import sand3d as s3d

HALF_WIDTH = 12.7
HALF_DEPTH = 10.16
BLOCK_HEIGHT = 25.4
BOSS_OFFSET_Y = 2.54
BOSS_RADIUS = 2.54
BOSS_HEIGHT = 1.27

block = s3d.box("Block", 2 * HALF_WIDTH, 2 * HALF_DEPTH, BLOCK_HEIGHT)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), y=BOSS_OFFSET_Y, z=BLOCK_HEIGHT)
s3d.join(block, boss)