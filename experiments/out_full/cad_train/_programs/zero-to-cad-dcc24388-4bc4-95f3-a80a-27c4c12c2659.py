import sand3d as s3d

PLATE_SIDE = 80.0
PLATE_THICKNESS = 12.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 20.0
HOLE_DIAMETER = 4.0
HOLE_PATTERN_RADIUS = BOSS_DIAMETER / 2 + 10.0
EDGE_CHAMFER = 2.0
KEY_SLOT_WIDTH = 5.0
KEY_SLOT_LENGTH = BOSS_DIAMETER - 10.0
SPACING_ANGLE = 60.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_SIDE, PLATE_SIDE, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS / 2)
plate = s3d.join(plate, boss)
slot = s3d.at(s3d.extrude("KeySlot", s3d.rect(KEY_SLOT_LENGTH, KEY_SLOT_WIDTH, chamfer=EDGE_CHAMFER), BOSS_HEIGHT + 2.0), z=PLATE_THICKNESS / 2)
plate = s3d.cut(plate, slot)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(6, HOLE_PATTERN_RADIUS, angle=SPACING_ANGLE))