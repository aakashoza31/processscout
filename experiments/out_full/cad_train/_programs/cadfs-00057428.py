import sand3d as s3d

WIDTH = 66.63
HEIGHT = 57.96
DEPTH = 138.15
FILLET_RADIUS = 25.4
FILLET_SEGMENTS = 24

body = s3d.box("FilletedExtrusion", WIDTH, HEIGHT, DEPTH)
s3d.fillet(body, FILLET_RADIUS, edges="top")
s3d.at(body, z=DEPTH / 2)
s3d.transform(body, x=0, y=0, z=0)