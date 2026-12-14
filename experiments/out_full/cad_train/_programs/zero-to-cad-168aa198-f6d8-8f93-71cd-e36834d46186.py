import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 30.0
BASE_THICKNESS = 8.0
EDGE_CHAMFER = 1.5
BOSS_DIAMETER = 14.0
BOSS_HEIGHT = 6.0
SLOT_LENGTH = 60.0
SLOT_WIDTH = 4.0
SLOT_SPACING = 9.0

base = s3d.extrude("ParametricPart", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=EDGE_CHAMFER), BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)
slot = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BASE_THICKNESS + BOSS_HEIGHT + 2 * EDGE_CHAMFER)
frames = s3d.grid(1, 3, 0, SLOT_SPACING).move(z=-EDGE_CHAMFER)
s3d.cut(base, s3d.at(slot, on=frames))