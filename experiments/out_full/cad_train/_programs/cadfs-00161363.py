import sand3d as s3d

BASE_RADIUS = 6.15
BASE_DEPTH = 1.3
BOSS_RADIUS = 1.1
TOP_BOSS_DEPTH = 2.0
BOTTOM_BOSS_DEPTH = 2.0
OUTER_BOSS_OFFSET = 4.62
OUTER_BOSS_X = 4.0

body = s3d.at(s3d.cylinder("main body", BASE_RADIUS * 2, BASE_DEPTH), z=BOTTOM_BOSS_DEPTH)
top_boss = s3d.at(s3d.cylinder("top bosses", BOSS_RADIUS * 2, TOP_BOSS_DEPTH), z=BOTTOM_BOSS_DEPTH + BASE_DEPTH, on=[s3d.Frame((0, OUTER_BOSS_OFFSET, 0)), s3d.Frame((-OUTER_BOSS_X, -OUTER_BOSS_OFFSET / 2, 0)), s3d.Frame((OUTER_BOSS_X, -OUTER_BOSS_OFFSET / 2, 0))])
s3d.join(body, top_boss)
bottom_boss = s3d.cylinder("bottom boss", BOSS_RADIUS * 2, BOTTOM_BOSS_DEPTH)
s3d.join(body, bottom_boss)
