import sand3d as s3d

WIDTH = 40
HEIGHT = 40
LENGTH = 750
HOLE_RADIUS = 3
HOLE_DEPTH = 25
HOLE_CENTER_OFFSET = 15
HOLE_END_OFFSET = 30
BOOLEAN_TOLERANCE = 0.001

body = s3d.box("square_prism", WIDTH, HEIGHT, LENGTH)
s3d.hole(body, HOLE_RADIUS * 2, on=s3d.Frame((0, 0, 0), normal=(0, 0, 1)), depth=HOLE_DEPTH)
s3d.hole(body, HOLE_RADIUS * 2, on=s3d.Frame((HOLE_CENTER_OFFSET - WIDTH / 2, HEIGHT / 2, HOLE_END_OFFSET), normal=(0, 1, 0)), depth=HOLE_DEPTH)
s3d.hole(body, HOLE_RADIUS * 2, on=s3d.Frame((-WIDTH / 2, HEIGHT / 2 - HOLE_CENTER_OFFSET, HOLE_END_OFFSET), normal=(1, 0, 0)), depth=HOLE_DEPTH)
