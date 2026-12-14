import sand3d as s3d

OVAL_WIDTH = 40
OVAL_HEIGHT = 30
SQUARE_SIZE = 40
OVERALL_LENGTH = 70

bottom = s3d.at(s3d.ellipse(OVAL_WIDTH * 2, OVAL_HEIGHT * 2), z=0)
top = s3d.at(s3d.rect(SQUARE_SIZE, SQUARE_SIZE), z=OVERALL_LENGTH)
shape = s3d.loft("Loft", bottom, top)
