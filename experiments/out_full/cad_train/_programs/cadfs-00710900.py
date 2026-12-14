import sand3d as s3d

PLATE_WIDTH = 112.89
PLATE_HEIGHT = 83.67
PLATE_THICKNESS = 25.4
EDGE_RADIUS = 5.08
BOSS_CENTER_X = 53.03
BOSS_CENTER_Y = 42.81
BOSS_RADIUS = 34.8
BOSS_DEPTH = 25.4
BOSS_CHAMFER = 5.08

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.fillet(plate, EDGE_RADIUS, edges="all")
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_DEPTH + 0.5)
s3d.chamfer(boss, BOSS_CHAMFER, edges="top")
boss = s3d.at(boss, x=BOSS_CENTER_X - PLATE_WIDTH / 2, y=BOSS_CENTER_Y - PLATE_HEIGHT / 2, z=PLATE_THICKNESS - 0.5)
s3d.join(plate, boss)
