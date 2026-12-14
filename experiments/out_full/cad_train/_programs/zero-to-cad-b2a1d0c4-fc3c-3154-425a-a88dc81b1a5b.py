import sand3d as s3d

RECT_WIDTH = 30.0
RECT_HEIGHT = 20.0
THICK = 5.0

loft = s3d.loft("Loft", s3d.rect(RECT_WIDTH, RECT_HEIGHT), s3d.at(s3d.circle(RECT_WIDTH), z=THICK))