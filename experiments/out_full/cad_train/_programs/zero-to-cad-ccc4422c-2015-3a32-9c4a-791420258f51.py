import sand3d as s3d

OUTER_DIAMETER = 80.0
LID_THICKNESS = 2.0
SKIRT_HEIGHT = 5.0
WALL_THICKNESS = 3.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 8.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 40.0
CHAMFER = 0.5

plate = s3d.cylinder("plate", OUTER_DIAMETER, LID_THICKNESS)
skirt = s3d.tube("skirt", OUTER_DIAMETER, OUTER_DIAMETER - 2 * WALL_THICKNESS, SKIRT_HEIGHT)
skirt = s3d.at(skirt, z=LID_THICKNESS)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT - CHAMFER)
boss = s3d.at(boss, z=LID_THICKNESS - 0.01)
boss_cap = s3d.cone("boss chamfer", BOSS_DIAMETER, CHAMFER, d2=BOSS_DIAMETER - 2 * CHAMFER)
boss_cap = s3d.at(boss_cap, z=LID_THICKNESS - 0.01 + BOSS_HEIGHT - CHAMFER)
s3d.join(plate, skirt, boss, boss_cap)
s3d.hole(plate, HOLE_DIAMETER, on=[(-HOLE_SPACING / 2, 0), (HOLE_SPACING / 2, 0)])