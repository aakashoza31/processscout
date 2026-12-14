import sand3d as s3d
WIDTH = 130.0
HEIGHT = 130.0
CORNER_RADIUS = 20.0
THICKNESS = 1.0

panel = s3d.extrude("Panel", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)