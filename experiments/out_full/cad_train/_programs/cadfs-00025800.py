import sand3d as s3d

HALF_SIDE = 47.5
SIDE_LENGTH = 2 * HALF_SIDE
THICKNESS = 2.5

plate = s3d.extrude("ExtrudedRectangle", s3d.rect(SIDE_LENGTH, SIDE_LENGTH), THICKNESS)