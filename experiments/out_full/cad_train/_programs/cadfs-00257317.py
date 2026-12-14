import sand3d as s3d

WIDTH = 5.0
HEIGHT = 5.8
LENGTH = 25.0
FILLET_RADIUS = 0.3

part = s3d.extrude("RoundedRectangularPrism", s3d.rect(WIDTH, HEIGHT), LENGTH)
s3d.fillet(part, FILLET_RADIUS, edges="side")