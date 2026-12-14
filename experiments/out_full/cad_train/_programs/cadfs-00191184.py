import sand3d as s3d

HALF_WIDTH = 285.75
HALF_LENGTH = 298.45
DEPTH = 31.75

plate = s3d.box("ExtrudedRectangle", 2 * HALF_WIDTH, 2 * HALF_LENGTH, DEPTH)
