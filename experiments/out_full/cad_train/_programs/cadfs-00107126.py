import sand3d as s3d

BLOCK_WIDTH = 8
BLOCK_DEPTH = 8
BLOCK_HEIGHT = 9.6
HOLE_DIAMETER = 4.8
BOSS_DIAMETER = 4.8
BOSS_HEIGHT = 2

block = s3d.box("MainBlock", BLOCK_WIDTH, BLOCK_DEPTH, BLOCK_HEIGHT)
s3d.hole(block, HOLE_DIAMETER, depth=None, on=s3d.Frame((0, 0, 5.6), normal=(1, 0, 0)))
boss = s3d.at(s3d.cylinder("TopBoss", BOSS_DIAMETER, BOSS_HEIGHT), x=0, y=0, z=BLOCK_HEIGHT)
s3d.join(block, boss)