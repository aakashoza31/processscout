import sand3d as s3d

LEAF_LENGTH = 80
LEAF_WIDTH = 30
LEAF_THICKNESS = 5
SLOT_LENGTH = 12
SLOT_WIDTH = LEAF_WIDTH * 0.6
SLOT_OFFSET = LEAF_LENGTH / 2 - SLOT_LENGTH / 2 - 5
BOSS_DIAMETER = 15
BOSS_HEIGHT = 10
PIN_HOLE_DIAMETER = 5
MOUNT_CHAMFER = 1
RIB_HEIGHT = 2
RIB_THICKNESS = 2
RIB_OFFSET = 8

leaf = s3d.extrude("Leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH), LEAF_THICKNESS)
s3d.pocket(leaf, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=LEAF_THICKNESS, on=[s3d.Frame((-SLOT_OFFSET, 0, LEAF_THICKNESS)), s3d.Frame((SLOT_OFFSET, 0, LEAF_THICKNESS))])
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=LEAF_THICKNESS)
s3d.join(leaf, boss)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, LEAF_WIDTH, RIB_HEIGHT), x=LEAF_LENGTH / 2 - RIB_OFFSET, z=LEAF_THICKNESS)
other_rib = s3d.transform(s3d.copy(ribs), mirror="x")
s3d.join(leaf, ribs, other_rib)
s3d.hole(leaf, PIN_HOLE_DIAMETER)
s3d.chamfer(leaf, MOUNT_CHAMFER, edges="bottom")