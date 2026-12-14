import sand3d as s3d

HALF_WIDTH = 20.56
HALF_HEIGHT = 10.05
EXTRUSION_DEPTH = 25.4

part = s3d.box("FilletedExtrusion", 2 * HALF_WIDTH, 2 * HALF_HEIGHT, EXTRUSION_DEPTH)