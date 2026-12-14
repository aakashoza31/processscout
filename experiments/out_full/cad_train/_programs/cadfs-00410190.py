import sand3d as s3d

WIDTH = 92.09
HEIGHT = 92.18
DEPTH = 25.4
FILLET_RADIUS = 5.08

part = s3d.extrude("FilletedExtrusion", s3d.rect(WIDTH, HEIGHT), DEPTH)
s3d.fillet(part, FILLET_RADIUS, edges="top")