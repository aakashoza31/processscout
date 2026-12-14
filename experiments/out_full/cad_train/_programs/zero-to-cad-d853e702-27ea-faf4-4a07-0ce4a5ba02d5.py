import sand3d as s3d

BASE_LENGTH = 100.0
BASE_WIDTH = 30.0
BASE_THICKNESS = 8.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 6.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 6.0
RELIEF_DEPTH = 2.0
RELIEF_RADIUS = 5.0
CHAMFER_SIZE = 1.0

rail = s3d.box("BaseRail", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.hole(rail, 2 * BOSS_RADIUS)
slot = s3d.extrude("SideSlot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BASE_THICKNESS)
slot = s3d.at(slot, x=-BASE_LENGTH / 2 + SLOT_LENGTH / 2 + 5.0)
s3d.cut(rail, slot)
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
s3d.join(rail, boss)
s3d.chamfer(rail, CHAMFER_SIZE, edges="bottom")