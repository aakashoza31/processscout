import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 20.0
PLATE_THICKNESS = 10.0
LIP_WIDTH = 5.0
LIP_HEIGHT = 8.0
TAP_DIAMETER = 8.0
BEVEL_DEPTH = 1.0
BOSS_DIAMETER = TAP_DIAMETER + 4.0
BOSS_HEIGHT = PLATE_THICKNESS / 2.0
OVERLAP = 0.5
base = s3d.extrude("base", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
s3d.hole(base, INNER_DIAMETER, depth=PLATE_THICKNESS)
rect = s3d.box("base_rect", OUTER_DIAMETER / 2, OUTER_DIAMETER / 4, PLATE_THICKNESS)
s3d.join(base, rect)
lip = s3d.extrude("lip", s3d.circle(OUTER_DIAMETER + 2 * LIP_WIDTH), LIP_HEIGHT, on=s3d.Frame((0, 0, PLATE_THICKNESS)))
s3d.hole(lip, OUTER_DIAMETER - 2 * OVERLAP, depth=LIP_HEIGHT)
s3d.join(base, lip)
s3d.hole(base, TAP_DIAMETER, depth=PLATE_THICKNESS + LIP_HEIGHT)
s3d.box("slot_tool", 2 * LIP_WIDTH, BEVEL_DEPTH, 2 * BEVEL_DEPTH).transform if False else None
slot = s3d.box("slot", 2 * LIP_WIDTH, BEVEL_DEPTH, 2 * BEVEL_DEPTH)
slot = s3d.at(slot, y=OUTER_DIAMETER / 2 + LIP_WIDTH / 2, z=PLATE_THICKNESS + LIP_HEIGHT - BEVEL_DEPTH)
s3d.cut(base, slot)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.at(boss, z=PLATE_THICKNESS - BOSS_HEIGHT / 2)
s3d.join(base, boss)