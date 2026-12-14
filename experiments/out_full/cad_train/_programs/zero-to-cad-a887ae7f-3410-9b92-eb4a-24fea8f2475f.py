import sand3d as s3d

SQUARE_SIZE = 50.0
CIRCLE_DIAMETER = 30.0
BRACKET_LENGTH = 80.0

loft = s3d.loft("square_to_circle_loft", s3d.rect(SQUARE_SIZE, SQUARE_SIZE), s3d.at(s3d.circle(CIRCLE_DIAMETER), z=BRACKET_LENGTH))