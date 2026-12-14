import sand3d as s3d

PLATE_WIDTH = 40
PLATE_THICKNESS = 2
BOSS_RADIUS = 12.5
BOSS_HEIGHT = 4
BOSS_TOP_FILLET = 2

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_WIDTH, PLATE_THICKNESS)
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
boss = s3d.fillet(boss, BOSS_TOP_FILLET, edges="top")
boss = s3d.at(boss, z=PLATE_THICKNESS)
s3d.join(plate, boss)