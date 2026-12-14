import sand3d as s3d

HALF_LENGTH = 78.82
HALF_WIDTH = 27.65
EXTRUSION_DEPTH = 25.4

plate = s3d.extrude("ExtrudedRectangle", s3d.rect(2 * HALF_LENGTH, 2 * HALF_WIDTH), EXTRUSION_DEPTH)