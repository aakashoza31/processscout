import sand3d as s3d
import math

MAIN_RADIUS = 16.0
MAIN_DEPTH = 12.0
BOSS_RADIUS = 2.5
BOSS_OFFSET = 13.5
BOSS_DEPTH = 15.0
BORE_RADIUS = 5.675
BORE_DEPTH = 10.0
FILLET_RADIUS = 1.0

body = s3d.cylinder("MainBody", MAIN_RADIUS * 2, MAIN_DEPTH)
boss = s3d.transform(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_DEPTH), y=BOSS_OFFSET + 0.01, z=MAIN_DEPTH)
s3d.join(body, boss)
s3d.hole(body, BORE_RADIUS * 2, depth=BORE_DEPTH, on=body.face("bottom"))
s3d.soften(body, FILLET_RADIUS, angle=30)