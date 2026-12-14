import sand3d as s3d

WIDTH = 1828.8
HEIGHT = 2133.6
DEPTH = 355.6
EXTRUDE_OFFSET = 25.4
CORNER_RADIUS = 101.6
EDGE_RADIUS = 25.4

solid = s3d.extrude("RoundedRectangularSolid", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), DEPTH)
s3d.fillet(solid, EDGE_RADIUS, edges="top bottom")
