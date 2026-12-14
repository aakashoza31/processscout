import sand3d as s3d

WIDTH = 156.7
HEIGHT = 621.4
DEPTH = 196.3
FILLET_RADIUS = 12.7

part = s3d.extrude("RoundedPrism", s3d.rect(WIDTH, DEPTH, r=FILLET_RADIUS), HEIGHT)