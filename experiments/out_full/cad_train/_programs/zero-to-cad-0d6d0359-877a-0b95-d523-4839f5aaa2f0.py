import sand3d as s3d

OUTER_DIAMETER = 80.0
BASE_THICKNESS = 5.0
BEVEL = 2.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 10.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0
MARGIN = 5.0
SLOT_CENTER_OFFSET = OUTER_DIAMETER / 2 - SLOT_LENGTH / 2 - MARGIN
TOTAL_THICKNESS = BASE_THICKNESS + BOSS_HEIGHT

base = s3d.cylinder("Part", OUTER_DIAMETER, BASE_THICKNESS)
s3d.chamfer(base, BEVEL, edges="top bottom")
s3d.join(base, s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT))
s3d.cut(base, s3d.cylinder("Base cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, BASE_THICKNESS - WALL_THICKNESS))
boss_cavity = s3d.at(s3d.cylinder("Boss cavity", BOSS_DIAMETER - 2 * WALL_THICKNESS, BOSS_HEIGHT), z=1)
s3d.cut(base, boss_cavity)
slot = s3d.at(s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, TOTAL_THICKNESS + 2 * WALL_THICKNESS), z=0)
s3d.cut(base, s3d.at(slot, on=s3d.ring(4, SLOT_CENTER_OFFSET)))