import sand3d as s3d

HALF_WIDTH = 1.77
HALF_HEIGHT = 1.8
EXTRUSION_DEPTH = 3

part = s3d.extrude("ExtrudedRectangle", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT), EXTRUSION_DEPTH)