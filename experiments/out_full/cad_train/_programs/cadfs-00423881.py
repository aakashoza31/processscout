import sand3d as s3d

WIDTH = 203.2
HEIGHT = 147.47
DEPTH = 44.196
FILLET_RADIUS = 5.08

block = s3d.box("FilletedBlock", WIDTH, HEIGHT, DEPTH)
s3d.fillet(block, FILLET_RADIUS, edges="top")
