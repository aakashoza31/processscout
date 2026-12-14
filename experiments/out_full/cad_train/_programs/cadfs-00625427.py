import sand3d as s3d

WIDTH = 131.25
HEIGHT = 72.67
EXTRUSION_DEPTH = 43.8
FILLET_RADIUS = 3.62

part = s3d.extrude("RoundedExtrusion", s3d.rect(WIDTH, HEIGHT, r=FILLET_RADIUS), EXTRUSION_DEPTH)