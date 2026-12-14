import sand3d as s3d

OUTER_RADIUS = 12.7
BOSS_RADIUS = 7.14
HOLE_RADIUS = 1.5875
BASE_THICKNESS = 3.175
BOSS_HEIGHT = 6.35
SEGMENT_COUNT = 96

flange = s3d.extrude("Stepped flange", s3d.circle(OUTER_RADIUS * 2), BASE_THICKNESS)
boss = s3d.at(s3d.extrude("Boss", s3d.circle(BOSS_RADIUS * 2), BOSS_HEIGHT - BASE_THICKNESS), z=BASE_THICKNESS)
s3d.join(flange, boss)
s3d.hole(flange, HOLE_RADIUS * 2)