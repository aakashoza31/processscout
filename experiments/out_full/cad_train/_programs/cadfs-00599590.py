import sand3d as s3d

LARGE_RADIUS = 63.5
SMALL_RADIUS = 38.1
LOFT_DEPTH = 25.4

loft = s3d.loft("Loft", s3d.circle(2 * SMALL_RADIUS), s3d.at(s3d.circle(2 * LARGE_RADIUS), z=LOFT_DEPTH))