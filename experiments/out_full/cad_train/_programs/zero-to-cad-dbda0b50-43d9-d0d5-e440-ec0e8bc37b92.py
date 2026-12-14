import sand3d as s3d

SQUARE_SIZE = 12.0
CIRCLE_DIAMETER = 6.0
LOFT_HEIGHT = 30.0

square = s3d.at(s3d.rect(SQUARE_SIZE, SQUARE_SIZE))
circle = s3d.at(s3d.circle(CIRCLE_DIAMETER), z=LOFT_HEIGHT)
loft = s3d.loft("Loft", square, circle)