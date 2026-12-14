import sand3d as s3d

BOX_WIDTH = 1
BOX_DEPTH = 1
BOX_HEIGHT = 1
BOSS_RADIUS = 0.4
BOSS_HEIGHT = 0.5

block = s3d.box("Block", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BOX_HEIGHT)
s3d.join(block, boss)