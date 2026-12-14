import sand3d as s3d

HALF_LENGTH = 245
HALF_WIDTH = 27.5
DEPTH = 12

plate = s3d.box("RectangularExtrusion", 2 * HALF_LENGTH, 2 * HALF_WIDTH, DEPTH)