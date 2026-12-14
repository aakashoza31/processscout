import sand3d as s3d

LENGTH = 101.6
WIDTH = 50.8
DEPTH = 25.4
HOLE_DIAMETER = 12.7

body = s3d.box("Body", LENGTH, WIDTH, DEPTH)
s3d.hole(body, HOLE_DIAMETER, on=(-24.9, 0))