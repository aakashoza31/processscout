import sand3d as s3d

LENGTH = 80
WIDTH = 30
THICKNESS = 10
DIAMETER = 20

part = s3d.box("Part", LENGTH, WIDTH, THICKNESS)
s3d.hole(part, DIAMETER)