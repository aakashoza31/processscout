import sand3d as s3d

BLOCK_LENGTH = 70
BLOCK_WIDTH = 40
BLOCK_THICKNESS = 15
BOSS_DIAMETER = 20
BOSS_HEIGHT = 8
CLAMP_HOLE_DIAMETER = 6

block = s3d.extrude("block", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), BLOCK_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BLOCK_THICKNESS)
s3d.join(block, boss)
s3d.hole(block, CLAMP_HOLE_DIAMETER)
