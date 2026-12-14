import sand3d as s3d

SHAFT_RADIUS = 27.09
SHAFT_LENGTH = 1397
BOSS_CENTER_X = 43.75
BOSS_RADIUS = 23.91
BOSS_HEIGHT = 85.852
TIP_RADIUS = 14.2
TIP_HEIGHT = 38.354
SEGMENT_COUNT = 96

shaft = s3d.extrude("Shaft", s3d.polygon(SEGMENT_COUNT, 2 * SHAFT_RADIUS), SHAFT_LENGTH)
shaft = s3d.at(shaft, x=-SHAFT_LENGTH / 2, y=0, z=SHAFT_RADIUS, ry=90)
boss = s3d.extrude("Boss", s3d.polygon(SEGMENT_COUNT, 2 * BOSS_RADIUS), BOSS_HEIGHT)
boss = s3d.at(boss, x=BOSS_CENTER_X - SHAFT_LENGTH / 2, y=0, z=SHAFT_RADIUS)
tip = s3d.extrude("Tip", s3d.polygon(SEGMENT_COUNT, 2 * TIP_RADIUS), TIP_HEIGHT)
tip = s3d.at(tip, x=BOSS_CENTER_X - SHAFT_LENGTH / 2, y=0, z=SHAFT_RADIUS + BOSS_HEIGHT)
s3d.join(shaft, boss, tip)