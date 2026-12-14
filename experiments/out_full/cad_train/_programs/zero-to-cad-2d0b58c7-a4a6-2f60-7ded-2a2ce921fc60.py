import sand3d as s3d

BASE_WIDTH = 100.0
BASE_HEIGHT = 80.0
BASE_THICKNESS = 5.0
CHAMFER_DIST = 0.8
BOSS_DIA = 10.0
BOSS_HEIGHT = 3.0
HOLE_DIA = 4.0
HOLE_OFFSET = 10.0

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_HEIGHT, chamfer=CHAMFER_DIST), BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIA, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIA, on=s3d.grid(2, 2, BASE_WIDTH - 2 * HOLE_OFFSET, BASE_HEIGHT - 2 * HOLE_OFFSET))