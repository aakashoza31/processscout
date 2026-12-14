import sand3d as s3d

WIDTH = 80.0
DEPTH = 50.0
THICKNESS = 5.0
CHAMFER = 1.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 3.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
SLOT_SPACING_X = 30.0
SLOT_SPACING_Y = 20.0

plate = s3d.extrude("plate", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), THICKNESS)
slots = s3d.extrude("slot cutters", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, chamfer=CHAMFER), THICKNESS * 3)
s3d.at(slots, z=-THICKNESS)
s3d.cut(plate, s3d.at(s3d.copy(slots), x=-SLOT_SPACING_X / 2, y=-SLOT_SPACING_Y / 2), s3d.at(s3d.copy(slots), x=SLOT_SPACING_X / 2, y=-SLOT_SPACING_Y / 2), s3d.at(s3d.copy(slots), x=-SLOT_SPACING_X / 2, y=SLOT_SPACING_Y / 2), s3d.at(slots, x=SLOT_SPACING_X / 2, y=SLOT_SPACING_Y / 2))
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT + THICKNESS / 10)
s3d.at(boss, z=THICKNESS + (BOSS_HEIGHT - THICKNESS / 10) / 2 - (BOSS_HEIGHT + THICKNESS / 10) / 2)
s3d.join(plate, boss)