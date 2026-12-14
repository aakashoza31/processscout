import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 4.0
EDGE_FILLET_RADIUS = 2.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 6.0
SLOT_LENGTH = 8.0
SLOT_WIDTH = 4.0
SLOT_SPACING_X = 12.0
SLOT_SPACING_Y = 12.0
BORDER_MARGIN = 8.0

plate = s3d.extrude("result", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=EDGE_FILLET_RADIUS), PLATE_THICKNESS)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(plate, boss)
slot_tool = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), 3 * PLATE_THICKNESS)
slot_tool = s3d.at(slot_tool, z=-PLATE_THICKNESS)
slots = s3d.at(slot_tool, on=s3d.grid(6, 4, SLOT_SPACING_X, SLOT_SPACING_Y))
s3d.cut(plate, slots)