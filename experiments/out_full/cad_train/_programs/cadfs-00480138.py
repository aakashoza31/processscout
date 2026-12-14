import sand3d as s3d

LENGTH = 45.0
WIDTH = 15.0
THICKNESS = 1.0
CORNER_RADIUS = 1.0

plate = s3d.extrude("Rounded plate", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), THICKNESS)
