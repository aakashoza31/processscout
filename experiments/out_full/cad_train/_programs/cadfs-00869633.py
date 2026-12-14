import sand3d as s3d

HALF_WIDTH = 76.5
HALF_HEIGHT = 36
CORNER_RADIUS = 10
DEPTH = 40
OFFSET = 25

solid = s3d.extrude("Rounded solid", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT, r=CORNER_RADIUS), DEPTH)
