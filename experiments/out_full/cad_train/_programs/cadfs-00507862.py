import sand3d as s3d

WIDTH = 228.6
DEPTH = 177.8
HEIGHT = 38.1
OFFSET = 25.4
FILLET_RADIUS = 12.7

plate = s3d.extrude("FilletedExtrusion", s3d.rect(WIDTH, DEPTH, r=FILLET_RADIUS), HEIGHT)
s3d.at(plate, z=0)