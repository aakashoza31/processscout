import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_THICKNESS = 5.0
BASE_FILLET_RADIUS = 2.0
BOSS_HEX_DIAMETER = 20.0
BOSS_HEIGHT = 15.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 40.0
SLOT_OFFSET = 5.0
CHAMFER = 0.8
CUTTER_EXTRA_DEPTH = BASE_THICKNESS + 2 * CHAMFER

base = s3d.extrude("Socket", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=BASE_FILLET_RADIUS), BASE_THICKNESS)
boss = s3d.at(s3d.extrude("Boss", s3d.polygon(6, BOSS_HEX_DIAMETER), BOSS_HEIGHT), x=BASE_WIDTH / 2, y=BASE_DEPTH / 2)
s3d.join(base, boss)
slot = s3d.at(s3d.extrude("SlotCutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), CUTTER_EXTRA_DEPTH), x=-SLOT_OFFSET, z=-CHAMFER)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER, edges="top bottom")