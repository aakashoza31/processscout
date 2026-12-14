import sand3d as s3d

HALF_LENGTH = 750
HALF_WIDTH = 440
EXTRUSION_DEPTH = 5

part = s3d.box("ExtrudedRectangle", 2 * HALF_LENGTH, 2 * HALF_WIDTH, EXTRUSION_DEPTH)