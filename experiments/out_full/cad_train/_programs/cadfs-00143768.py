import sand3d as s3d

HALF_WIDTH = 421
HALF_HEIGHT = 446
EXTRUSION_DEPTH = 0.4

plate = s3d.box("ExtrudedRectangle", 2 * HALF_WIDTH, 2 * HALF_HEIGHT, EXTRUSION_DEPTH)