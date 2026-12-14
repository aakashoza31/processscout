import sand3d as s3d

WIDTH = 80.82
HEIGHT = 79.68
DEPTH = 50.8
FILLET_RADIUS = 5.08

part = s3d.extrude("FilletedExtrusion", s3d.rect(WIDTH, HEIGHT), DEPTH)
s3d.fillet(part, FILLET_RADIUS, edges="all")