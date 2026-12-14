import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 60.0
BASE_THICKNESS = 8.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 4.0
PENETRATION = 0.2
HEX_RADIUS = HEX_FLAT_TO_FLAT / (2 * math.cos(math.radians(30)))
BASE_RADIUS = HEX_FLAT_TO_FLAT / 2

base = s3d.extrude("Base", s3d.polygon(6, 2 * BASE_RADIUS), BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT + PENETRATION), z=BASE_THICKNESS - PENETRATION)
s3d.join(base, boss)