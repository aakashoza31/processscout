import sand3d as s3d

WIDTH = 114.3
HEIGHT = 152.4
DEPTH = 230.0
FILLET_RADIUS = 5.08

part = s3d.extrude("RoundedExtrusion", s3d.rect(WIDTH, HEIGHT, r=FILLET_RADIUS), DEPTH)