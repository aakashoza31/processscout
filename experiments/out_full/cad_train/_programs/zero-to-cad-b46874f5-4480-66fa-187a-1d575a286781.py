import sand3d as s3d

OUTER_DIAMETER = 70.0
THICKNESS = 8.0
INNER_DIAMETER = 40.0
BOSS_DIAMETER = 50.0
BOSS_HEIGHT = 2.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
SLOT_RADIUS = 25.0
CHAMFER = 0.8

base = s3d.cylinder("transpiled_part", OUTER_DIAMETER, THICKNESS)
s3d.hole(base, INNER_DIAMETER)
slot = s3d.at(s3d.box("slot_cutter", SLOT_LENGTH, SLOT_WIDTH, THICKNESS + BOSS_HEIGHT + 2 * THICKNESS), x=SLOT_RADIUS, z=THICKNESS / 2 - (THICKNESS + BOSS_HEIGHT + 2 * THICKNESS) / 2)
s3d.cut(base, slot)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=THICKNESS)
s3d.join(base, boss)