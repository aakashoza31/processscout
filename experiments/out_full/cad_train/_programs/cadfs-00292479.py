import sand3d as s3d

HALF_WIDTH = 6.35
WIDTH = 2 * HALF_WIDTH
DEPTH = 34.925

part = s3d.extrude("ExtrudedRectangle", s3d.rect(WIDTH, WIDTH), DEPTH)