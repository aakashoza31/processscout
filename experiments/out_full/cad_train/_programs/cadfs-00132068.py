import sand3d as s3d

WIDTH = 16.0
HEIGHT = 22.0
THICKNESS = 6.0
HOLE_DIAMETER = 10.0

part = s3d.box("Part", WIDTH, HEIGHT, THICKNESS)
s3d.hole(part, HOLE_DIAMETER, on=(0, -2.0))