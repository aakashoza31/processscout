import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
COVER_THICKNESS = 8.0
CORNER_RADIUS = 6.0
BEVEL_SEGMENTS = 16

plate = s3d.extrude("Cover", s3d.rect(COVER_LENGTH, COVER_WIDTH), COVER_THICKNESS)
s3d.fillet(plate, CORNER_RADIUS, edges="side")