import sand3d as s3d

WIDTH = 750.0
HEIGHT = 500.0
DEPTH = 500.0
HOLE_DIAMETER = 100.0

solid = s3d.box("Solid", WIDTH, HEIGHT, DEPTH)
s3d.hole(solid, HOLE_DIAMETER)
