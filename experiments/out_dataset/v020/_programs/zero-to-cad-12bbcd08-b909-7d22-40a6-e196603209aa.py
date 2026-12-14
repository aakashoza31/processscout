import sand3d as s3d

WIDTH = 80
DEPTH = 60
THICKNESS = 8
CENTER_HOLE = 18
SMALL_HOLE = 6
HOLE_X = 27
HOLE_Y = 15

plate = s3d.extrude("plate", s3d.rect(WIDTH, DEPTH), THICKNESS)
s3d.hole(plate, CENTER_HOLE)
s3d.hole(plate, SMALL_HOLE, on=[(0, -HOLE_Y), (0, HOLE_Y), (-HOLE_X, 0), (HOLE_X, 0)])