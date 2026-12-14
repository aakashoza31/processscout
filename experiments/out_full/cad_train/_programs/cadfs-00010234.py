import sand3d as s3d

WIDTH = 20.0
HEIGHT = WIDTH
LENGTH = 380.0
WALL = 2.0
OUTER_RADIUS = 3.0
INNER_RADIUS = OUTER_RADIUS - WALL
HOLE_DIAMETER = 8.0
HOLE_Z_1 = 18.0
HOLE_Z_2 = 268.0

outer = s3d.extrude("outer_tube", s3d.rect(WIDTH, HEIGHT, r=OUTER_RADIUS), LENGTH)
inner = s3d.extrude("inner_void", s3d.rect(WIDTH - 2 * WALL, HEIGHT - 2 * WALL, r=INNER_RADIUS), LENGTH)
tube = s3d.cut(outer, inner)
s3d.hole(tube, HOLE_DIAMETER, on=s3d.Frame((0, -WIDTH / 2, HOLE_Z_1), normal=(0, -1, 0)))
s3d.hole(tube, HOLE_DIAMETER, on=s3d.Frame((0, -WIDTH / 2, HOLE_Z_2), normal=(0, -1, 0)))