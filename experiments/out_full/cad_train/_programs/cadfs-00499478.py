import sand3d as s3d
import math

HEX_RADIUS = 4.43
HEX_HALF_HEIGHT = 3.84
BASE_DEPTH = 3.0
BOSS_RADIUS = 3.6
BOSS_HEIGHT = 1.5
DRAFT_ANGLE = 6.0
BOSS_TOP_RADIUS = BOSS_RADIUS - BOSS_HEIGHT * math.tan(math.radians(DRAFT_ANGLE))
HOLE_RADIUS = 2.5

base = s3d.extrude("hex base", s3d.polygon(6, HEX_RADIUS * 2), BASE_DEPTH)
s3d.hole(base, HOLE_RADIUS * 2)
boss = s3d.extrude("drafted boss", s3d.circle(BOSS_RADIUS * 2), BOSS_HEIGHT, taper=DRAFT_ANGLE)
boss = s3d.at(boss, z=BASE_DEPTH)
s3d.hole(boss, HOLE_RADIUS * 2)
s3d.join(base, boss)