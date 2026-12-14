import sand3d as s3d

WIDTH = 1835
HEIGHT = 5260
CORNER_RADIUS = 150
EXTRUSION_DEPTH = 1810

body = s3d.extrude("RoundedRectangularPrism", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), EXTRUSION_DEPTH)