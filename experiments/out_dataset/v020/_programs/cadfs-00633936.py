import sand3d as s3d

BASE_HALF_X = 11.0
BASE_HALF_Y = 6.0
BASE_DEPTH = 22.0
BASE_Z = 25.0
FLANGE_HALF_X = 16.0
FLANGE_HALF_Y = 6.0
FLANGE_THICKNESS = 3.0
FLANGE_Z = 40.0
BOSS_LEFT_CENTER_X = -5.0
BOSS_LEFT_RADIUS = 6.0
BOSS_RIGHT_CENTER_X = 2.0625
BOSS_RIGHT_RADIUS = 2.9375
BOSS_HEIGHT = 4.0
BOSS_Z = BASE_Z + BASE_DEPTH
HOLE_RADIUS = 1.25
HOLE_X_POSITIONS = (-13.5, 13.5)

body = s3d.box("body", 2 * BASE_HALF_X, 2 * BASE_HALF_Y, BASE_DEPTH)
body = s3d.at(body, z=0)
flange = s3d.at(s3d.box("flange", 2 * FLANGE_HALF_X, 2 * FLANGE_HALF_Y, FLANGE_THICKNESS), z=FLANGE_Z - BASE_Z)
s3d.join(body, flange)
left_boss = s3d.at(s3d.cylinder("left boss", 2 * BOSS_LEFT_RADIUS, BOSS_HEIGHT), x=BOSS_LEFT_CENTER_X, z=BOSS_Z - BASE_Z)
right_boss = s3d.at(s3d.cylinder("right boss", 2 * BOSS_RIGHT_RADIUS, BOSS_HEIGHT), x=BOSS_RIGHT_CENTER_X, z=BOSS_Z - BASE_Z)
s3d.join(body, left_boss, right_boss)
s3d.hole(body, 2 * HOLE_RADIUS, depth=BOSS_HEIGHT + 2, on=s3d.Frame((BOSS_RIGHT_CENTER_X, 0, BOSS_Z - BASE_Z + BOSS_HEIGHT)))
s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, 2 * 13.5).move(z=FLANGE_Z - BASE_Z + FLANGE_THICKNESS))