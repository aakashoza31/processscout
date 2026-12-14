import sand3d as s3d

LEAF_WIDTH = 80.0
LEAF_HEIGHT = 50.0
LEAF_THICKNESS = 6.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 12.0
CHAMFER_SIZE = 1.5

leaf = s3d.extrude("Leaf", s3d.rect(LEAF_WIDTH, LEAF_HEIGHT, chamfer=CHAMFER_SIZE), LEAF_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=LEAF_THICKNESS)
s3d.join(leaf, boss)