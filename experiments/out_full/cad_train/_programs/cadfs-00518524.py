import sand3d as s3d

HALF_WIDTH = 34.15
HALF_DEPTH = 28.46
LOFT_HEIGHT = 76.2
TOP_RADIUS = 22.56

loft = s3d.loft("Loft", s3d.rect(2 * HALF_WIDTH, 2 * HALF_DEPTH), s3d.at(s3d.circle(2 * TOP_RADIUS), z=LOFT_HEIGHT))