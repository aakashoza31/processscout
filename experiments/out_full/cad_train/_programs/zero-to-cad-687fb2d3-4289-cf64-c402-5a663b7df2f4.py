import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 12.0
SLOT_DIAMETER = 6.0
SLOT_OFFSET = 15.0
NUM_SLOTS = 8
CHAMFER = 1.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 4.0
BOSS_OFFSET = 25.0
COLUMN_WIDTH = 8.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0

base = s3d.cylinder("Z spacer", OUTER_DIAMETER, THICKNESS)
s3d.hole(base, INNER_DIAMETER)
rib = s3d.at(s3d.tube("Outer rib", OUTER_DIAMETER, OUTER_DIAMETER - RIB_THICKNESS, RIB_HEIGHT), z=THICKNESS - RIB_HEIGHT)
s3d.join(base, rib)
column = s3d.at(s3d.box("Connecting column", COLUMN_WIDTH, COLUMN_WIDTH, THICKNESS), x=BOSS_OFFSET / 2)
s3d.join(base, column)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=BOSS_OFFSET, z=THICKNESS)
boss = s3d.chamfer(boss, CHAMFER, edges="top")
s3d.join(base, boss)
s3d.hole(base, SLOT_DIAMETER, on=s3d.ring(NUM_SLOTS, INNER_DIAMETER / 2 + SLOT_OFFSET))