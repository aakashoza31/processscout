import sand3d as s3d

CENTER_SPACING = 180.975
LEFT_OUTER_RADIUS = 42.8625
RIGHT_OUTER_RADIUS = 33.3375
LEFT_BORE_RADIUS = 25.4
RIGHT_BORE_RADIUS = 17.4625
BASE_THICKNESS = 19.05
LEFT_BOSS_LOWER = 15.875
LEFT_BOSS_UPPER = 34.925
RIGHT_BOSS_LOWER = 6.35
RIGHT_BOSS_UPPER = 25.4

body = s3d.extrude("LinkBody", s3d.poly([(0, LEFT_OUTER_RADIUS), (CENTER_SPACING, RIGHT_OUTER_RADIUS), (CENTER_SPACING, -RIGHT_OUTER_RADIUS), (0, -LEFT_OUTER_RADIUS)]), BASE_THICKNESS)
left_boss = s3d.extrude("LeftBoss", s3d.circle(LEFT_OUTER_RADIUS * 2), LEFT_BOSS_LOWER + LEFT_BOSS_UPPER, both=True)
left_boss = s3d.at(left_boss, z=(LEFT_BOSS_UPPER - LEFT_BOSS_LOWER) / 2)
right_boss = s3d.extrude("RightBoss", s3d.circle(RIGHT_OUTER_RADIUS * 2), RIGHT_BOSS_LOWER + RIGHT_BOSS_UPPER, both=True)
right_boss = s3d.at(right_boss, x=CENTER_SPACING, z=(RIGHT_BOSS_UPPER - RIGHT_BOSS_LOWER) / 2)
body = s3d.join(body, left_boss, right_boss)
body = s3d.hole(body, LEFT_BORE_RADIUS * 2, on=(0, 0))
body = s3d.hole(body, RIGHT_BORE_RADIUS * 2, on=(CENTER_SPACING, 0))
s3d.transform(body, x=-CENTER_SPACING / 2, z=LEFT_BOSS_LOWER)
