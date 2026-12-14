import sand3d as s3d

WIDTH = 160.0
HEIGHT = 160.0
OFFSET_DISTANCE = 25.4
DEPTH = 20.0
FILLET_RADIUS = 5.08

part = s3d.box("FilletedExtrusion", WIDTH, HEIGHT, DEPTH)
s3d.fillet(part, FILLET_RADIUS, edges="all")
