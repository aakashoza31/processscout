import sand3d as s3d

WIDTH = 20
DEPTH = 20
HEIGHT = 20
FILLET_RADIUS = 1
FILLET_SEGMENTS = 8

box = s3d.box("FilletedBox", WIDTH, DEPTH, HEIGHT)
s3d.fillet(box, FILLET_RADIUS, edges="bottom")