import sand3d as s3d

WIDTH = 300.0
DEPTH = 200.0
HEIGHT = 100.0
CORNER_RADIUS = 10.0
HOLE_DIAMETER = 30.0
HOLE_X = 129.94
HOLE_Y = 15.82
block = s3d.extrude("RoundedBlock", s3d.rect(WIDTH, DEPTH, r=CORNER_RADIUS), HEIGHT)
s3d.hole(block, HOLE_DIAMETER, on=(HOLE_X, HOLE_Y))