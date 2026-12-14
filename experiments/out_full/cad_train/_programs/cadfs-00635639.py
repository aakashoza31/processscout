import sand3d as s3d

HALF_WIDTH = 8230
HALF_LENGTH = 20115
THICKNESS = 25

plate = s3d.box("ExtrudedRectangle", 2 * HALF_WIDTH, 2 * HALF_LENGTH, THICKNESS)