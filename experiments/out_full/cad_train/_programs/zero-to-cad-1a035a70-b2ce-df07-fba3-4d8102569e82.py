import sand3d as s3d

WIDTH = 39.8
DEPTH = 39.8
HEIGHT = 80
TAPER_ANGLE = 5.0

body = s3d.extrude("tapered body", s3d.circle(WIDTH), HEIGHT, taper=TAPER_ANGLE)
