import sand3d as s3d

PLATE_WIDTH = 150.0
PLATE_HEIGHT = 100.0
PLATE_THICKNESS = 5.0
BOSS_RADIUS = 2.5
BOSS_HEIGHT = 5.0
BOSS_Y = 34.54

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
bosses = s3d.at(boss, on=s3d.grid(6, 1, 22, 0).move(y=BOSS_Y), z=PLATE_THICKNESS)
s3d.join(plate, bosses)