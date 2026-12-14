import sand3d as s3d

LENGTH = 130
WIDTH = 18
HEIGHT = 10
HOLE_DIAMETER = 3.15
HOLE_X = 5

body = s3d.box("Body", LENGTH, WIDTH, HEIGHT)
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((HOLE_X - LENGTH / 2, 0, HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)))