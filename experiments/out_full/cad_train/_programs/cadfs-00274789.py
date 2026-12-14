import sand3d as s3d
OUTER_RADIUS = 64.91
INNER_RADIUS = 43.97
THICKNESS = 3.175
STEP_DEPTH = 1.5875
STEP_OUTER_RADIUS = 61.84
STEP_INNER_RADIUS = 46.5
HOLE_1_X = -51.32
HOLE_1_Y = -20.18
HOLE_1_R = 1.86
HOLE_2_X = -52.73
HOLE_2_Y = 12.05
HOLE_2_R = 1.86
HOLE_3_X = 49.99
HOLE_3_Y = -20.91
HOLE_3_R = 1.23
HOLE_4_X = 51.85
HOLE_4_Y = -3.23
HOLE_4_R = 1.5
BOSS_Y = 66.69
BOSS_RADIUS = 3.24
BOSS_INNER_RADIUS = 2.48
plate = s3d.extrude("Ring", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
s3d.hole(plate, 2 * INNER_RADIUS)
s3d.hole(plate, 2 * HOLE_1_R, on=(HOLE_1_X, HOLE_1_Y))
s3d.hole(plate, 2 * HOLE_2_R, on=(HOLE_2_X, HOLE_2_Y))
s3d.hole(plate, 2 * HOLE_3_R, on=(HOLE_3_X, HOLE_3_Y))
s3d.hole(plate, 2 * HOLE_4_R, on=(HOLE_4_X, HOLE_4_Y))
recess = s3d.extrude("Recess", s3d.circle(2 * STEP_OUTER_RADIUS), STEP_DEPTH)
s3d.hole(recess, 2 * STEP_INNER_RADIUS)
s3d.at(recess, z=THICKNESS - STEP_DEPTH)
s3d.cut(plate, recess)
boss = s3d.at(s3d.cylinder("Top tab", 2 * BOSS_RADIUS, THICKNESS), y=BOSS_Y)
s3d.join(plate, boss)
detail = s3d.at(s3d.cylinder("Tab detail", 2 * BOSS_INNER_RADIUS, THICKNESS / 2), y=BOSS_Y, z=THICKNESS / 4)
s3d.join(plate, detail)