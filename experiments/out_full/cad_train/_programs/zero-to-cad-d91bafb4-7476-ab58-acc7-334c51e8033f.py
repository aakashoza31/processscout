import sand3d as s3d

LEVER_LENGTH = 80.0
LEVER_WIDTH = 30.0
LEVER_THICKNESS = 10.0
FILLET_RADIUS = 2.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 5.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 15.0
POCKET_DEPTH = 6.0
PIN_HOLE_DIA = 6.0
PIN_HOLE_OFFSET = 20.0
POCKET_OFFSET_FROM_END = 10.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0
SLOT_OFFSET = 15.0
BOSS_DIA = 8.0
BOSS_HEIGHT = 4.0
BOSS_OFFSET = 10.0

body = s3d.extrude("lever", s3d.rect(LEVER_LENGTH, LEVER_WIDTH, r=FILLET_RADIUS), LEVER_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, LEVER_WIDTH, RIB_HEIGHT), x=LEVER_LENGTH / 2 + RIB_WIDTH / 2, z=(LEVER_THICKNESS - RIB_HEIGHT) / 2)
s3d.join(body, rib, s3d.transform(s3d.copy(rib), mirror="x"))
pocket_center_x = LEVER_LENGTH / 2 - POCKET_OFFSET_FROM_END - POCKET_LENGTH / 2
pocket = s3d.at(s3d.box("pocket_tool", POCKET_LENGTH, POCKET_WIDTH, POCKET_DEPTH), x=pocket_center_x, z=LEVER_THICKNESS - POCKET_DEPTH / 2)
s3d.cut(body, pocket)
slot_center_x = -LEVER_LENGTH / 2 + SLOT_OFFSET + SLOT_LENGTH / 2
slot = s3d.at(s3d.box("slot_tool", LEVER_THICKNESS, SLOT_LENGTH, SLOT_WIDTH), x=-LEVER_LENGTH / 2 - RIB_WIDTH + LEVER_THICKNESS / 2, y=slot_center_x, z=LEVER_THICKNESS / 2)
s3d.cut(body, slot)
boss_center_x = LEVER_LENGTH / 2 - BOSS_OFFSET
boss = s3d.at(s3d.cylinder("boss", BOSS_DIA, BOSS_HEIGHT), x=boss_center_x, z=LEVER_THICKNESS)
s3d.join(body, boss)
pin_center_x = LEVER_LENGTH / 2 - PIN_HOLE_OFFSET
s3d.hole(body, PIN_HOLE_DIA, on=(pin_center_x, 0))