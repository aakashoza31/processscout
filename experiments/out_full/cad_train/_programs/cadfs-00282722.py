import sand3d as s3d

WIDTH = 150
DEPTH = 150
HEIGHT = 75
FILLET_RADIUS = 5

part = s3d.box("FilletedExtrusion", WIDTH, DEPTH, HEIGHT)
s3d.fillet(part, FILLET_RADIUS)