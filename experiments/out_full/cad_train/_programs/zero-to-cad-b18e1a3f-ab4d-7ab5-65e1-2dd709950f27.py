import sand3d as s3d

WIDTH = 10
DEPTH = 20
HEIGHT = 30
HOLE_DIAMETER = 5

part = s3d.box("part", WIDTH, DEPTH, HEIGHT)
s3d.hole(part, HOLE_DIAMETER)
