import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
RING_THICKNESS = 10.0
HUB_HEIGHT = 6.0
BOSS_WIDTH = 15.0
BOSS_HEIGHT = 3.0
CHAMFER_SIZE = 2.0

ring_height = RING_THICKNESS - HUB_HEIGHT
boss_offset = OUTER_DIAMETER / 2.0 - 20.0
ring = s3d.tube("Ring", OUTER_DIAMETER, INNER_DIAMETER, ring_height)
boss = s3d.extrude("Boss", s3d.rect(BOSS_WIDTH, BOSS_WIDTH), BOSS_HEIGHT)
boss = s3d.chamfer(boss, CHAMFER_SIZE, edges="top")
boss = s3d.at(boss, x=boss_offset, z=ring_height)
s3d.join(ring, boss)