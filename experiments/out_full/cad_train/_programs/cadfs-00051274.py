import sand3d as s3d

LENGTH = 9.32
WIDTH = 4.316
THICKNESS = 1.27
CORNER_RADIUS = 1.55

plate = s3d.extrude("plate", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), THICKNESS)
