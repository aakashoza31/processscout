import sand3d as s3d

LEAF_WIDTH = 60.0
LEAF_HEIGHT = 40.0
LEAF_THICKNESS = 5.0
INNER_CUT_WIDTH = 48.0
INNER_CUT_HEIGHT = 28.0
BOSS_WIDTH = 20.0
BOSS_HEIGHT = 30.0
BOSS_EXTRA = 3.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 25.0
SLOT_OFFSET_Y = 8.0
SLOT_OFFSET_X = 12.0
CORNER_HOLE_DIA = 3.0
CORNER_HOLE_OFFSET = 8.0
CHAMFER_DIST = 1.5
SLOT_CUTTER_EXTRA = 2.0
HOLE_CUTTER_EXTRA = LEAF_THICKNESS + BOSS_EXTRA + 2.0
BOOLEAN_OVERLAP = 0.01

leaf = s3d.extrude("Leaf", s3d.rect(LEAF_WIDTH, LEAF_HEIGHT), LEAF_THICKNESS)
opening = s3d.extrude("Opening", s3d.rect(INNER_CUT_WIDTH, INNER_CUT_HEIGHT), LEAF_THICKNESS + BOOLEAN_OVERLAP * 2)
leaf = s3d.cut(leaf, s3d.at(opening, z=-BOOLEAN_OVERLAP))
boss = s3d.box("Boss", BOSS_WIDTH, BOSS_HEIGHT, LEAF_THICKNESS + BOSS_EXTRA)
leaf = s3d.join(leaf, boss)
slots = s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), LEAF_THICKNESS + BOSS_EXTRA + SLOT_CUTTER_EXTRA), x=SLOT_OFFSET_X, y=-SLOT_OFFSET_Y, z=-1)
other_slot = s3d.transform(s3d.copy(slots), mirror="x")
leaf = s3d.cut(leaf, slots, other_slot)
leaf = s3d.chamfer(leaf, CHAMFER_DIST, edges="top bottom")