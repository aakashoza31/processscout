import sand3d as s3d

OVAL_WIDTH = 28.0
OVAL_HEIGHT = 14.0
RECT_WIDTH = 20.0
RECT_LENGTH = 12.0
ARM_LENGTH = 80.0

loft = s3d.loft("Loft", s3d.at(s3d.ellipse(OVAL_WIDTH, OVAL_HEIGHT), z=0), s3d.at(s3d.rect(RECT_WIDTH, RECT_LENGTH), z=ARM_LENGTH))