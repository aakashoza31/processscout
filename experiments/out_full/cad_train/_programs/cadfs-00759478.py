import sand3d as s3d
import math

BASE_RADIUS = 6.41
BASE_ROTATION = math.atan2(0.0337, 6.41)
BASE_THICKNESS = 2.5
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 1.0
SIDE_COUNT = 6

base = s3d.extrude("hexagonal base", s3d.polygon(SIDE_COUNT, 2 * BASE_RADIUS), BASE_THICKNESS)
s3d.at(base, rz=BASE_ROTATION * 180 / math.pi)
boss = s3d.at(s3d.cylinder("circular boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BASE_THICKNESS)