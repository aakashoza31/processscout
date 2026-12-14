import sand3d as s3d

HALF_LENGTH = 75
HALF_WIDTH = 3
THICKNESS = 0.5
EXTRUSION_OFFSET = 25.4

plate = s3d.box("ExtrudedRectangle", 2 * HALF_LENGTH, 2 * HALF_WIDTH, THICKNESS)
