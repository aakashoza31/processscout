import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
THICKNESS = 3.0
EDGE_CHAMFER = 5.0
BOSS_SIZE = 20.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0
END_MARGIN = 10.0

leaf = s3d.extrude("Leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH, chamfer=EDGE_CHAMFER), THICKNESS)
s3d.pocket(leaf, s3d.rect(BOSS_SIZE, BOSS_SIZE), depth=THICKNESS)
slot_spacing = (LEAF_LENGTH - 2 * END_MARGIN - 3 * SLOT_LENGTH) / 4
slots = s3d.grid(3, 1, SLOT_LENGTH + slot_spacing).move(x=-LEAF_LENGTH / 2 + END_MARGIN + SLOT_LENGTH / 2 + (SLOT_LENGTH + slot_spacing))
s3d.pocket(leaf, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=THICKNESS, on=slots)
