import sand3d as s3d

WIDTH = 42
DEPTH = 42
HEIGHT = 33
CORNER = 2.5
BOSS_D = 19
BOSS_H = 3
SHAFT_D = 4.5
SHAFT_H = 9
HOLE_D = 2.5
HOLE_PITCH = 30
LUG_LENGTH = 15
LUG_WIDTH = 4
LUG_HEIGHT = 1.5
body = s3d.extrude("housing", s3d.rect(WIDTH, DEPTH, chamfer=CORNER), HEIGHT)
s3d.hole(body, HOLE_D, on=s3d.grid(2, 2, HOLE_PITCH, HOLE_PITCH))
boss = s3d.at(s3d.cylinder("boss", BOSS_D, BOSS_H), z=HEIGHT)
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_D, SHAFT_H), z=HEIGHT + BOSS_H)
lug = s3d.at(s3d.extrude("index_lug", s3d.slot(LUG_LENGTH, LUG_WIDTH), LUG_HEIGHT), y=-8, z=HEIGHT)
s3d.join(body, boss, shaft, lug)