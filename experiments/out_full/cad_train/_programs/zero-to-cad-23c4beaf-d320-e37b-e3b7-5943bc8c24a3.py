import sand3d as s3d
import math

WIDTH = 80.0
DEPTH = 80.0
THICKNESS = 6.0
CHAMFER = 1.0
BOSS_HEIGHT = 8.0
BOSS_DIAMETER = 20.0
HEX_SIDE = 4.0

base = s3d.extrude("Base", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), THICKNESS)
s3d.hole(base, HEX_SIDE, on=s3d.grid(int(WIDTH / (3.0 * HEX_SIDE)) + 1, int(DEPTH / (math.sqrt(3.0) * HEX_SIDE)) + 1, 3.0 * HEX_SIDE, math.sqrt(3.0) * HEX_SIDE))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=THICKNESS)
s3d.join(base, boss)