import sand3d as s3d

WIDTH = 80
DEPTH = 60
HEIGHT = 50
BOSS_DIAMETER = 18
BOSS_HEIGHT = 15

body = s3d.box("body", WIDTH, DEPTH, HEIGHT)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=HEIGHT)
s3d.join(body, boss)
