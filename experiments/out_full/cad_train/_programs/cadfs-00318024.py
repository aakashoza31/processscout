import sand3d as s3d

HALF_SIDE = 38.1
CIRCLE_RADIUS = 25.4
LOFT_LENGTH = 254.0

loft = s3d.loft("Square_to_circle_loft", s3d.at(s3d.rect(HALF_SIDE * 2, HALF_SIDE * 2), z=0), s3d.at(s3d.circle(CIRCLE_RADIUS * 2), z=LOFT_LENGTH))