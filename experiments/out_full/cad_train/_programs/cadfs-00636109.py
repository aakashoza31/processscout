import sand3d as s3d

BAR_WIDTH = 25.4
BAR_LENGTH = 254.0
BAR_DEPTH = 25.4
WALL_THICKNESS = 3.175
BOSS_RADIUS = 12.7

body = s3d.box("Body", BAR_WIDTH, BAR_LENGTH, BAR_DEPTH)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, WALL_THICKNESS), x=BAR_WIDTH / 2 + WALL_THICKNESS / 2, y=BAR_LENGTH / 2 - BOSS_RADIUS, z=BAR_DEPTH / 2, ry=90)
s3d.join(body, boss)