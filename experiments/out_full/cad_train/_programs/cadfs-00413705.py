import sand3d as s3d

MAJOR_RADIUS = 952.5
MINOR_RADIUS = 571.5
EXTRUSION_DEPTH = 12.7
SEGMENT_COUNT = 256

shape = s3d.extrude("EllipticalExtrusion", s3d.ellipse(2 * MAJOR_RADIUS, 2 * MINOR_RADIUS), EXTRUSION_DEPTH)