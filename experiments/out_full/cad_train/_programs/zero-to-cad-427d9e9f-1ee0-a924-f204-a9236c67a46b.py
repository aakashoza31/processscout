import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_THICKNESS = 8.0
INNER_WIDTH = 68.0
INNER_DEPTH = 48.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 6.0
HOLE_DIAMETER = 5.5
HOLE_OFFSET = 25.0
CHAMFER_DISTANCE = 1.5

plate = s3d.box("plate", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
s3d.pocket(plate, s3d.rect(INNER_WIDTH, INNER_DEPTH), depth=BASE_THICKNESS - BOSS_HEIGHT / 2)
s3d.chamfer(plate, CHAMFER_DISTANCE)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=0)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))