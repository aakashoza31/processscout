import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 40.0
LEAF_THICKNESS = 8.0
TAB_LENGTH = 12.0
TAB_WIDTH = 8.0
CHAMFER_SIZE = 2.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 4.0
PIN_HOLE_DIAMETER = 6.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 30.0
SLOT_SPACING = 6.0
NUM_SLOTS = 4
MOUNT_HOLE_DIAMETER = 5.0
RIB_WIDTH = LEAF_WIDTH * 0.2
RIB_THICKNESS = 2.0

leaf = s3d.extrude("leaf", s3d.rect(LEAF_WIDTH, LEAF_LENGTH), LEAF_THICKNESS)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_LENGTH, LEAF_THICKNESS), x=LEAF_WIDTH / 2 + TAB_WIDTH / 2)
leaf = s3d.join(leaf, tab)
leaf = s3d.chamfer(leaf, CHAMFER_SIZE, edges="top", angle=45)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=LEAF_THICKNESS)
leaf = s3d.join(leaf, boss)
leaf = s3d.hole(leaf, PIN_HOLE_DIAMETER)
slots = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_LENGTH, LEAF_THICKNESS), on=s3d.grid(1, NUM_SLOTS, 0, SLOT_WIDTH + SLOT_SPACING))
leaf = s3d.cut(leaf, slots)
hole_y = LEAF_LENGTH / 2 - CHAMFER_SIZE - MOUNT_HOLE_DIAMETER / 2
leaf = s3d.hole(leaf, MOUNT_HOLE_DIAMETER, on=[s3d.Frame((0, hole_y, 0)), s3d.Frame((0, -hole_y, 0))])
rib = s3d.at(s3d.box("rib", RIB_WIDTH, LEAF_LENGTH, RIB_THICKNESS), z=-RIB_THICKNESS)
leaf = s3d.join(leaf, rib)
leaf = s3d.chamfer(leaf, CHAMFER_SIZE / 2, edges="side", angle=45)