import sand3d as s3d

BASE_WIDTH = 80.0
BASE_HEIGHT = 50.0
BASE_THICKNESS = 8.0
BOSS_RADIUS = 15.0
BOSS_HEIGHT = 20.0
CHAMFER = 0.8
EDGE_MARGIN = 3.0
HOLE_DIA = 5.0
COUNTERSINK_DIA = 9.0
COUNTERSINK_ANGLE = 90.0

base = s3d.extrude("Bracket", s3d.rect(BASE_WIDTH, BASE_HEIGHT, chamfer=CHAMFER), BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=0)
s3d.join(base, boss)
s3d.hole(base, COUNTERSINK_DIA, depth=BASE_THICKNESS + BOSS_HEIGHT, on=s3d.ring(4, BOSS_RADIUS - EDGE_MARGIN, start=0, angle=360))