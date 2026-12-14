import sand3d as s3d

HALF_WIDTH = 60.96
HALF_DEPTH = 44.45
LOFT_HEIGHT = 88.9
TOP_RADIUS = 38.1

loft = s3d.loft("Loft", s3d.rect(2 * HALF_WIDTH, 2 * HALF_DEPTH), s3d.at(s3d.circle(2 * TOP_RADIUS), z=LOFT_HEIGHT))
