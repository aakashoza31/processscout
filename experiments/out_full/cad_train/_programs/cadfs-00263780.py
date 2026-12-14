import sand3d as s3d

HALF_WIDTH = 38.1
HALF_HEIGHT = 76.2
CORNER_RADIUS = 3.81
DEPTH = 101.6

body = s3d.extrude("Enclosure", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT, r=CORNER_RADIUS), DEPTH)
body = s3d.transform(body, y=DEPTH / 2, z=HALF_HEIGHT, rx=90)