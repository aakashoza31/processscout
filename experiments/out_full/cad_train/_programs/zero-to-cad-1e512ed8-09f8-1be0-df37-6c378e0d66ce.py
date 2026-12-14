import sand3d as s3d

PLATE_WIDTH = 70.0
PLATE_DEPTH = 30.0
PLATE_THICKNESS = 5.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 3.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0
SLOT_OFFSET_Y = 10.0
EDGE_FILLET = 2.0
EDGE_CHAMFER = 0.5

plate = s3d.extrude("Part", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS)
slot_tool = s3d.extrude("slot tool", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS * 2)
slot_tool = s3d.at(slot_tool, rz=90, z=-PLATE_THICKNESS / 2)
s3d.cut(plate, s3d.at(slot_tool, on=s3d.grid(2, 1, 2 * SLOT_OFFSET_Y)))
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
