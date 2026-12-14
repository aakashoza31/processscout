import sand3d as s3d
PLATE_LENGTH = 70.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 12.0
BOSS_BASE_RADIUS = 15.0
BOSS_HEIGHT = 20.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 30.0
TOP_CHAMFER = 0.8
plate = s3d.box("BasePlate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
boss = s3d.cylinder("Boss", 2 * BOSS_BASE_RADIUS, BOSS_HEIGHT - TOP_CHAMFER)
boss = s3d.at(boss, z=PLATE_THICKNESS - TOP_CHAMFER / 10)
boss_top = s3d.cone("BossTop", 2 * BOSS_BASE_RADIUS, TOP_CHAMFER, d2=2 * (BOSS_BASE_RADIUS - TOP_CHAMFER))
boss_top = s3d.at(boss_top, z=PLATE_THICKNESS + BOSS_HEIGHT - TOP_CHAMFER)
plate = s3d.join(plate, boss, boss_top)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))
