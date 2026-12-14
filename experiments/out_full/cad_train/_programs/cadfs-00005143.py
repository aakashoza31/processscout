import sand3d as s3d

HALF_WIDTH = 96.22
HALF_HEIGHT = 75.65
CORNER_RADIUS = 5.0
DEPTH = 25.0

body = s3d.extrude("RoundedExtrusion", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT, r=CORNER_RADIUS), DEPTH)