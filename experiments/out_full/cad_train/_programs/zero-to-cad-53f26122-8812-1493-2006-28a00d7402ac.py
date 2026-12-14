import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 6.0
FRAME_HEIGHT = 5.0
FRAME_OUTER_DIA = 70.0
FRAME_INNER_DIA = 50.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 8.0
HOLE_RADIUS = 2.0
HOLE_DEPTH = 4.0
FILLET_SIZE = 0.3

outer_radius = FRAME_OUTER_DIA / 2
apothem = outer_radius * math.cos(math.radians(30))
hole_center_radius = apothem - 5.0
plate = s3d.box("Part", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=s3d.ring(8, hole_center_radius).move(z=BASE_THICKNESS))
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(plate, boss)
s3d.fillet(plate, FILLET_SIZE, edges="top")