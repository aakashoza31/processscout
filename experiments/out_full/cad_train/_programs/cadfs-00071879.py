import sand3d as s3d

HALF_WIDTH = 45
HALF_LENGTH = 850
THICKNESS = 4

plate = s3d.extrude("ExtrudedRectangle", s3d.rect(2 * HALF_WIDTH, 2 * HALF_LENGTH), THICKNESS)
