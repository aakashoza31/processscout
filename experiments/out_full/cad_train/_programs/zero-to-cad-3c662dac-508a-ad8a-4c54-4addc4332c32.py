import sand3d as s3d

LENGTH = 20
WIDTH = 20
HEIGHT = 10
FILLET_RADIUS = 1
FILLET_SEGMENTS = 8

part = s3d.box("FilletedBox", LENGTH, WIDTH, HEIGHT)
s3d.fillet(part, FILLET_RADIUS, edges="top")