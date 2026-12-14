import sand3d as s3d

PLATE_X = 80
PLATE_Y = 60
PLATE_T = 15
BOSS_D = 32
BOSS_H = 5
CENTER_HOLE_D = 12
SMALL_HOLE_D = 8
SMALL_HOLE_Y = 20
EDGE_BEVEL = 0.8

plate = s3d.box("plate", PLATE_X, PLATE_Y, PLATE_T)
boss = s3d.cylinder("boss", BOSS_D, BOSS_H)
boss = s3d.chamfer(boss, EDGE_BEVEL, edges="top")
boss = s3d.at(boss, z=PLATE_T)
s3d.join(plate, boss)
s3d.hole(plate, CENTER_HOLE_D, csk=(CENTER_HOLE_D + 2 * EDGE_BEVEL, 90))
s3d.hole(plate, SMALL_HOLE_D, on=(0, SMALL_HOLE_Y))