import sand3d as s3d

WIDTH = 20
DEPTH = 20
HEIGHT = 10
FILLET_RADIUS = 1

block = s3d.box("FilletedBlock", WIDTH, DEPTH, HEIGHT)
s3d.fillet(block, FILLET_RADIUS, edges="top")