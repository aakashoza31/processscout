import sand3d as s3d

PLATE_X = 70
PLATE_Y = 60
PLATE_T = 5
BOSS_D = 14
BOSS_H = 10
HOLE_D = 4
HOLE_X = -22
HOLE_Y_NEAR = -6
HOLE_SPACING = 12

plate = s3d.box("plate", PLATE_X, PLATE_Y, PLATE_T)
boss = s3d.at(s3d.cylinder("boss", BOSS_D, BOSS_H), z=PLATE_T)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_D, on=[(HOLE_X, HOLE_Y_NEAR), (HOLE_X, HOLE_Y_NEAR + HOLE_SPACING)])