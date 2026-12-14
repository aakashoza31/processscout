import sand3d as s3d

LEAF_LENGTH = 70.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 5.0
BOSS_FLAT_TO_FLAT = 12.0
BOSS_HEIGHT = 4.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 42.0
SLOT_SPACING = 12.0
TIP_FILLET_RADIUS = 0.1
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_OFFSET = 8.0
RIB_HEIGHT = 1.5
RIB_WIDTH = 6.0
RIB_SPACING = 12.0
EDGE_CHAMFER = 0.15

RIB_Y_EXTENT = LEAF_WIDTH - 2 * SLOT_WIDTH - 4.0
CUTTER_HEIGHT = 2 * LEAF_THICKNESS
RIB_GRID_OFFSET = -LEAF_LENGTH / 2 + RIB_SPACING + 3 * RIB_SPACING / 2

leaf = s3d.box("leaf", LEAF_LENGTH, LEAF_WIDTH, LEAF_THICKNESS)
boss = s3d.extrude("hex boss", s3d.polygon(6, BOSS_FLAT_TO_FLAT), BOSS_HEIGHT)
boss = s3d.at(boss, rz=30)
s3d.join(leaf, boss)
s3d.hole(leaf, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, LEAF_LENGTH - 2 * MOUNT_HOLE_OFFSET))
slot_tools = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), CUTTER_HEIGHT), on=s3d.grid(1, 2, 0, SLOT_SPACING), z=-LEAF_THICKNESS / 2)
s3d.cut(leaf, slot_tools)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_Y_EXTENT, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING).move(x=RIB_GRID_OFFSET), z=LEAF_THICKNESS)
s3d.join(leaf, ribs)
s3d.soften(leaf, TIP_FILLET_RADIUS, angle=30)
s3d.chamfer(leaf, EDGE_CHAMFER, angle=45)