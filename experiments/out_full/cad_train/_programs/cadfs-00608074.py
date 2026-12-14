import sand3d as s3d

HALF_WIDTH = 850.9
HALF_HEIGHT = 330.2
THICKNESS = 19.05
OFFSET = 25.4

plate = s3d.box("ExtrudedRectangle", 2 * HALF_WIDTH, 2 * HALF_HEIGHT, THICKNESS)
