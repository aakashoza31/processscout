import sand3d as s3d
SQUARE_SIDE = 60.0
LOFT_HEIGHT = 50.0
CUP_DIAMETER = 40.0

loft = s3d.loft("Loft", s3d.rect(SQUARE_SIDE, SQUARE_SIDE), s3d.at(s3d.circle(CUP_DIAMETER), z=LOFT_HEIGHT))