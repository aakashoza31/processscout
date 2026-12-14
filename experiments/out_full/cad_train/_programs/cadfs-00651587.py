import sand3d as s3d

SHAFT_LENGTH = 60.0
BLOCK_LENGTH = 15.0
ELLIPSE_MAJOR_RADIUS = 4.3
ELLIPSE_MINOR_RADIUS = 1.325
BLOCK_HALF_WIDTH = 5.0
BLOCK_BOTTOM_Y = -0.275
BLOCK_TOP_Y = 2.925

shaft = s3d.extrude("elliptical_shaft", s3d.ellipse(2 * ELLIPSE_MAJOR_RADIUS, 2 * ELLIPSE_MINOR_RADIUS), SHAFT_LENGTH)
block = s3d.at(s3d.extrude("end_block", s3d.rect(2 * BLOCK_HALF_WIDTH, BLOCK_TOP_Y - BLOCK_BOTTOM_Y), BLOCK_LENGTH), z=SHAFT_LENGTH)
s3d.join(shaft, block)