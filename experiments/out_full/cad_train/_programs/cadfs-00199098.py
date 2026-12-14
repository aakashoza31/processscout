import sand3d as s3d

WIDTH = 3.0
LENGTH = 3.76
THICKNESS = 1.1
HOLE_DIAMETER = 0.6
HOLE_Y = -0.756
HOLE_DEPTH = 0.1

body = s3d.extrude("Part", s3d.rect(WIDTH, LENGTH), THICKNESS)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((0, HOLE_Y, 0), normal=(0, 0, 1)))