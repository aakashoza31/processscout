import sand3d as s3d

WIDTH = 6
DEPTH = 5.2
HEIGHT = 3
CORNER_RADIUS = 0.6
CAP_RADIUS = 0.3
BEVEL_SEGMENTS = 12

part = s3d.extrude("Rounded block", s3d.rect(WIDTH, DEPTH), HEIGHT)
s3d.fillet(part, CORNER_RADIUS, edges="side")
s3d.fillet(part, CAP_RADIUS, edges="top bottom")