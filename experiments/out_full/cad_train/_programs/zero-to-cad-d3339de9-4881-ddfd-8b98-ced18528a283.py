import sand3d as s3d
WIDTH = 4
DEPTH = 3
HEIGHT = 2
FILLET_RADIUS = 0.2
solid = s3d.extrude("RoundedRectangularSolid", s3d.rect(WIDTH, DEPTH, r=FILLET_RADIUS), HEIGHT)