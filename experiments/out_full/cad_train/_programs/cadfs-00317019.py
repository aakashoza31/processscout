import sand3d as s3d
import math

BASE_RADIUS = 118.68
BASE_THICKNESS = 12.7
BOSS_RADIUS = 13.87
BOSS_HEIGHT = 6.35
BOSS_X = -71.15
BOSS_Y = -68.46
TOOTH_START_X = -117.58
TOOTH_START_Y = -16.11
TOOTH_TIP_X = -135.53
TOOTH_TIP_Y = 0.0
TOOTH_END_X = -117.97
TOOTH_END_Y = 12.91

X_OFFSET = 8.42

base = s3d.at(s3d.cylinder("base", BASE_RADIUS * 2, BASE_THICKNESS), x=X_OFFSET, z=-BASE_THICKNESS / 2)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=BOSS_X + X_OFFSET, y=BOSS_Y, z=BASE_THICKNESS / 2)
s3d.join(base, boss)
tooth_profile = s3d.poly([
    (TOOTH_START_X + X_OFFSET, TOOTH_START_Y),
    (TOOTH_TIP_X + X_OFFSET, TOOTH_TIP_Y),
    (TOOTH_END_X + X_OFFSET, TOOTH_END_Y),
    s3d.arc(center=(X_OFFSET, 0), r=BASE_RADIUS, start=math.degrees(math.atan2(TOOTH_END_Y, TOOTH_END_X)), end=math.degrees(math.atan2(TOOTH_START_Y, TOOTH_START_X))),
])
tooth = s3d.extrude("tooth", tooth_profile, BASE_THICKNESS, on=s3d.Frame((0, 0, -BASE_THICKNESS / 2)))
s3d.join(base, tooth)