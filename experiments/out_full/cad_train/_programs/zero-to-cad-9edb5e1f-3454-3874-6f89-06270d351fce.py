import sand3d as s3d

WIDTH = 30
HEIGHT = 10
LENGTH = 80
FILLET_RADIUS = 3

part = s3d.extrude("RoundedExtrusion", s3d.rect(WIDTH, HEIGHT, r=FILLET_RADIUS), LENGTH)