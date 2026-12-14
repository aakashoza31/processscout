import sand3d as s3d

HALF_WIDTH = 215.9
HALF_LENGTH = 673.1
THICKNESS = 8.73

plate = s3d.box("Plate", 2 * HALF_WIDTH, 2 * HALF_LENGTH, THICKNESS)
