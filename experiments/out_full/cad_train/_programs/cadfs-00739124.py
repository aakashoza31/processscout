import sand3d as s3d

SIDE = 50.8
OUTER_RADIUS = 22.37
INNER_RADIUS = 18.73
BOSS_DEPTH = 78.486

block = s3d.box("block", SIDE, SIDE, SIDE)
s3d.hole(block, OUTER_RADIUS * 2)
boss = s3d.at(s3d.cylinder("boss", INNER_RADIUS * 2, BOSS_DEPTH), z=0)
s3d.join(block, boss)