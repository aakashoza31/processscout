import sand3d as s3d

BASE_RADIUS = 35
BASE_HEIGHT = 15
BOSS_RADIUS = 20
BOSS_HEIGHT = 15
BORE_RADIUS = 10
BASE_HOLE_RADIUS = 5
COUNTERBORE_RADIUS = 7
COUNTERBORE_DEPTH = 4
HOLE_X = 27.5
HOLE_A_X = -17.98
HOLE_A_Y = -20.81
HOLE_B_X = -13.47
HOLE_B_Y = 23.97

body = s3d.cylinder("body", BASE_RADIUS * 2, BASE_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BASE_HEIGHT)
s3d.join(body, boss)
rim_profile = s3d.circle(BASE_RADIUS * 2)
rim = s3d.extrude("rim", rim_profile, COUNTERBORE_DEPTH, on=s3d.Frame((0, 0, BASE_HEIGHT)))
s3d.hole(rim, BOSS_RADIUS * 2, depth=COUNTERBORE_DEPTH)
s3d.join(body, rim)
s3d.hole(body, BORE_RADIUS * 2)
s3d.hole(body, BASE_HOLE_RADIUS * 2, on=[(HOLE_A_X, HOLE_A_Y), (HOLE_B_X, HOLE_B_Y), (HOLE_X, 0)])
s3d.hole(body, COUNTERBORE_RADIUS * 2, depth=COUNTERBORE_DEPTH + 1, on=[(HOLE_A_X, -HOLE_A_Y), (HOLE_X, 0), (HOLE_B_X, -HOLE_B_Y)])