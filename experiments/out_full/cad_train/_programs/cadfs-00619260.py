import sand3d as s3d

HALF_WIDTH = 26.95
HALF_DEPTH = 24.91
BASE_HEIGHT = 25.4
OUTER_RADIUS = 13.6
INNER_RADIUS = 10.08
BOSS_TOP_HEIGHT = 33.02
BOSS_HEIGHT = BOSS_TOP_HEIGHT - BASE_HEIGHT

base = s3d.extrude("base", s3d.rect(2 * HALF_WIDTH, 2 * HALF_DEPTH), BASE_HEIGHT)
boss = s3d.extrude("boss", s3d.circle(2 * OUTER_RADIUS), BOSS_HEIGHT, on=s3d.Frame((0, 0, BASE_HEIGHT)))
s3d.join(base, boss)
s3d.hole(base, 2 * INNER_RADIUS, depth=BOSS_HEIGHT, on=(0, 0))