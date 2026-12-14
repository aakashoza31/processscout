import sand3d as s3d
KNOB_RADIUS = 30.0
KNOB_HEIGHT = 20.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 5.0
HEX_FLAT = 10.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
SLOT_WIDTH = 4.0
SLOT_LENGTH = 12.0
THROUGH_HOLE_DIAMETER = 4.0
BOOLEAN_MARGIN = 0.01

base = s3d.cylinder("Knob", 2 * KNOB_RADIUS, KNOB_HEIGHT)
s3d.fillet(base, FILLET_RADIUS, edges="bottom")
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
s3d.chamfer(boss, CHAMFER_DISTANCE, edges="top")
boss = s3d.at(boss, z=KNOB_HEIGHT)
s3d.join(base, boss)
s3d.hole(base, THROUGH_HOLE_DIAMETER)
slots = s3d.at(s3d.box("Grip slots", SLOT_LENGTH + 2 * BOOLEAN_MARGIN, SLOT_WIDTH + 2 * BOOLEAN_MARGIN, KNOB_HEIGHT + 2 * BOOLEAN_MARGIN), on=s3d.grid(2, 1, 48.0), z=5.0)
s3d.cut(base, slots)