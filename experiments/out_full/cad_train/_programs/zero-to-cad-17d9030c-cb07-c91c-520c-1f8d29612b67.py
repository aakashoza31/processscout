import sand3d as s3d

BASE_WIDTH = 80
BASE_DEPTH = 80
BASE_THICKNESS = 5
CIRCLE_RADIUS = 15
BOSS_HEIGHT = 8
CYLINDER_SEGMENTS = 96

base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_DEPTH), BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", CIRCLE_RADIUS * 2, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)