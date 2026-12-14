import sand3d as s3d

HALF_WIDTH = 611.1875
HALF_LENGTH = 1220.7875
THICKNESS = 3.175
BASE_Z = 0

plate = s3d.box("ExtrudedRectangle", 2 * HALF_WIDTH, 2 * HALF_LENGTH, THICKNESS)
