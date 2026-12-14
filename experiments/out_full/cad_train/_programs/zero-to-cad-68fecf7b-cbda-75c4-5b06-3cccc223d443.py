import sand3d as s3d

LENGTH = 10
WIDTH = 5
HEIGHT = 5
HOLE_DIAMETER = 2
HOLE_DEPTH = 2

part = s3d.box("part", LENGTH, WIDTH, HEIGHT)
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=part.face("top"))