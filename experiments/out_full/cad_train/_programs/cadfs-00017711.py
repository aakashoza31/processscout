import sand3d as s3d

OUTER_RADIUS = 12.5
BASE_THICKNESS = 0.8
BOSS_OUTER_RADIUS = 7.75
BORE_RADIUS = 6.75
BOSS_HEIGHT = 6.0

base = s3d.extrude("flange", s3d.circle(OUTER_RADIUS * 2), BASE_THICKNESS)
s3d.hole(base, BORE_RADIUS * 2)
boss = s3d.extrude("boss", s3d.circle(BOSS_OUTER_RADIUS * 2), BOSS_HEIGHT)
boss = s3d.at(boss, z=BASE_THICKNESS)
s3d.hole(boss, BORE_RADIUS * 2)
s3d.join(base, boss)