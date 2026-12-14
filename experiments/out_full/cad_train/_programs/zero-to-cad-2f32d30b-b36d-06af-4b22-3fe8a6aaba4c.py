import sand3d as s3d

OUTER_SIZE = 50.0
WALL = 4.0
INNER_SIZE = OUTER_SIZE - 2 * WALL
HEIGHT = 100.0

tube = s3d.extrude("Square_tube", s3d.rect(OUTER_SIZE, OUTER_SIZE), HEIGHT)
s3d.pocket(tube, s3d.rect(INNER_SIZE, INNER_SIZE), depth=HEIGHT, on=tube.face("top"))