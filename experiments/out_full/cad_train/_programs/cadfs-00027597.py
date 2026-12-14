import sand3d as s3d

HALF_WIDTH = 38.66
HALF_DEPTH = 41.51
HEIGHT = 25.4
WIDTH = 2 * HALF_WIDTH
DEPTH = 2 * HALF_DEPTH

part = s3d.box("ExtrudedRectangle", WIDTH, DEPTH, HEIGHT)