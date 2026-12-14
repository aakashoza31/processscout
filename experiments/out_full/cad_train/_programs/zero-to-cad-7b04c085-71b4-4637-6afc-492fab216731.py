import sand3d as s3d

LENGTH = 80.0
WIDTH = 60.0
HEIGHT = 20.0
POLYGON_SIDES = 3
POLYGON_DIAMETER = 12.0

part = s3d.box("Part", LENGTH, WIDTH, HEIGHT)
s3d.hole(part, POLYGON_DIAMETER, depth=HEIGHT, on=(0, 0))