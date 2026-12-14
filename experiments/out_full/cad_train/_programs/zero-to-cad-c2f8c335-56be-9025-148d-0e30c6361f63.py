import sand3d as s3d
BRACKET_WIDTH = 40.0
TOTAL_HEIGHT = 50.0
FRONT_THICKNESS = 12.0
REAR_THICKNESS = 2.0
WEB_HEIGHT = 30.0
GUIDE_SLOT_WIDTH = 8.0
GUIDE_SLOT_DEPTH = 4.0
BOSS_DIAMETER = 12.0
BOSS_DEPTH = 6.0
HOLE_DIAMETER = 4.0
CHAMFER_DIST = 1.0
bracket = s3d.extrude("Bracket", s3d.poly([(-6, 0), (6, 0), (6, TOTAL_HEIGHT), (-4, TOTAL_HEIGHT), (-4, WEB_HEIGHT), (-6, WEB_HEIGHT)]), BRACKET_WIDTH)
bracket = s3d.at(bracket, rx=90, y=BRACKET_WIDTH / 2)
slot = s3d.box("Guide slot tool", GUIDE_SLOT_DEPTH + 1, GUIDE_SLOT_WIDTH, GUIDE_SLOT_DEPTH)
slot = s3d.at(slot, x=FRONT_THICKNESS - GUIDE_SLOT_DEPTH / 2 + 0.5 - FRONT_THICKNESS / 2, y=0, z=WEB_HEIGHT - 5)
s3d.cut(bracket, slot)
boss = s3d.cylinder("Counterbore tool", BOSS_DIAMETER, BOSS_DEPTH + 1)
boss = s3d.at(boss, x=-FRONT_THICKNESS / 2 + BOSS_DEPTH / 2, y=0, z=TOTAL_HEIGHT / 2, ry=90)
s3d.cut(bracket, boss)
through = s3d.cylinder("Through hole tool", HOLE_DIAMETER, FRONT_THICKNESS + 1)
through = s3d.at(through, x=0, y=0, z=TOTAL_HEIGHT / 2, ry=90)
s3d.cut(bracket, through)