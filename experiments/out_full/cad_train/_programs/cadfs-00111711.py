import sand3d as s3d

WIDTH = 57.82
HEIGHT = 40.25
DEPTH = 43.58
HOLE_DIAMETER = 20

part = s3d.box("Part", WIDTH, DEPTH, HEIGHT)
s3d.hole(part, HOLE_DIAMETER)