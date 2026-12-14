import sand3d as s3d
import math

HEX_APOTHEM = 10.0
HEX_RADIUS = 2.0 * HEX_APOTHEM / math.sqrt(3.0)
HEX_HALF_WIDTH = HEX_APOTHEM / math.sqrt(3.0)
BASE_THICKNESS = 2.0
BOSS_SIDE = 5.0
BOSS_HEIGHT = 3.0

base = s3d.extrude("hexagonal base", s3d.polygon(6, 2 * HEX_RADIUS), BASE_THICKNESS)
boss = s3d.at(s3d.box("square boss", BOSS_SIDE, BOSS_SIDE, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)