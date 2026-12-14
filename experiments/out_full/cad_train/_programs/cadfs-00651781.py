import sand3d as s3d

MAIN_RADIUS = 17.5
MAIN_DEPTH = 15
MAIN_OFFSET = 25
BOSS_RADIUS = 4.5
BOSS_DEPTH = 3
BORE_RADIUS = 1.6
BORE_DEPTH = 5

body = s3d.cylinder("Body", 2 * MAIN_RADIUS, MAIN_DEPTH)
s3d.at(body, z=MAIN_OFFSET)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_DEPTH), z=MAIN_OFFSET + MAIN_DEPTH)
s3d.join(body, boss)
s3d.hole(body, 2 * BORE_RADIUS, depth=BORE_DEPTH, on=body.face("top"))
s3d.at(body, z=-MAIN_OFFSET)