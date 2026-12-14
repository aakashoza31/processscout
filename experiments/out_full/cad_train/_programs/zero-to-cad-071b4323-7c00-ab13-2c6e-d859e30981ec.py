import sand3d as s3d

PLATE_X = 30
PLATE_Y = 70
LOWER_X = 28
LOWER_Y = 68
LOWER_H = 2
BODY_H = 8
BOSS_D = 11
BOSS_H = 7
HOLE_D = 2.2
HOLE_DEPTH = 1.5
HOLE_X_PITCH = 17
HOLE_Y_PITCH = 17
HOLE_ROWS = 4

lower = s3d.box("lower ledge", LOWER_X, LOWER_Y, LOWER_H)
body = s3d.at(s3d.box("plate", PLATE_X, PLATE_Y, BODY_H), z=LOWER_H)
plate = s3d.join(body, lower)
boss = s3d.at(s3d.cylinder("boss", BOSS_D, BOSS_H), z=LOWER_H + BODY_H)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_D, depth=HOLE_DEPTH, on=s3d.grid(2, HOLE_ROWS, HOLE_X_PITCH, HOLE_Y_PITCH).move(y=-25.5))