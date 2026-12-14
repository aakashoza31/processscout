import sand3d as s3d

SQUARE_SIZE = 20.0
CAVITY_DIAMETER = 70.0
LOFT_HEIGHT = 30.0

bottom = s3d.circle(CAVITY_DIAMETER)
top = s3d.at(s3d.rect(SQUARE_SIZE, SQUARE_SIZE), z=LOFT_HEIGHT)
loft = s3d.loft("Loft", bottom, top)
