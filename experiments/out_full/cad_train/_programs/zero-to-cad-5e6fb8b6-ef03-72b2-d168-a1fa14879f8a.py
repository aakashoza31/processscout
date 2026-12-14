import sand3d as s3d

CIRCLE_DIA = 20.0
RECT_WIDTH = 30.0
RECT_HEIGHT = 12.0
ARM_LENGTH = 80.0

shape = s3d.loft("circle_to_rectangle_loft", s3d.at(s3d.circle(CIRCLE_DIA), z=0), s3d.at(s3d.rect(RECT_WIDTH, RECT_HEIGHT), z=ARM_LENGTH))