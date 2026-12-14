import sand3d as s3d

OUTER_DIAMETER = 60.0
THICKNESS = 5.0
BOSS_DIAMETER = 16.0
BOSS_HEIGHT = 4.0
CHAMFER = 0.5
SLOT_WIDTH = 4.0
SLOT_DEPTH = 1.0
HOLE_DIAMETER = 3.0
HOLE_COUNT = 3
HOLE_RADIUS = 30.0

base = s3d.cylinder("Disc", OUTER_DIAMETER, THICKNESS)
slot_outer = s3d.at(s3d.cylinder("Slot outer cutter", OUTER_DIAMETER, SLOT_DEPTH), z=(THICKNESS - SLOT_DEPTH) / 2)
slot_inner = s3d.at(s3d.cylinder("Slot inner cutter", OUTER_DIAMETER - 2 * SLOT_WIDTH, SLOT_DEPTH + 2.0), z=(THICKNESS - SLOT_DEPTH) / 2)
s3d.cut(slot_outer, slot_inner)
s3d.cut(base, slot_outer)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT - CHAMFER)
boss = s3d.at(boss, z=THICKNESS)
bevel = s3d.cone("Boss top chamfer", BOSS_DIAMETER, CHAMFER, d2=BOSS_DIAMETER - 2 * CHAMFER)
bevel = s3d.at(bevel, z=THICKNESS + BOSS_HEIGHT - CHAMFER)
s3d.join(base, boss, bevel)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS))