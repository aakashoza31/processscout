import sand3d as s3d

HALF_WIDTH = 282.575
HALF_HEIGHT = 266.7
DEPTH = 19.05

plate = s3d.box("ExtrudedRectangle", 2 * HALF_WIDTH, 2 * HALF_HEIGHT, DEPTH)
