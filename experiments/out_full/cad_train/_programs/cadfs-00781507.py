import sand3d as s3d

WIDTH = 350
HEIGHT = 310
DEPTH = 295
BASE_OFFSET = 25
BOSS_RADIUS = 60
BOSS_HEIGHT = 18
BOSS_OVERLAP = 1
BOSS_CENTERS = (70.19, 275.23)

body = s3d.box("Part", WIDTH, HEIGHT, DEPTH)
s3d.at(body, x=0, y=0, z=BASE_OFFSET)
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT + BOSS_OVERLAP)
bosses = s3d.at(boss, on=s3d.grid(2, 1, BOSS_CENTERS[1] - BOSS_CENTERS[0]), x=(BOSS_CENTERS[0] + BOSS_CENTERS[1]) / 2 - WIDTH / 2, y=30 - HEIGHT / 2, z=BASE_OFFSET + DEPTH - BOSS_OVERLAP)
s3d.join(body, bosses)