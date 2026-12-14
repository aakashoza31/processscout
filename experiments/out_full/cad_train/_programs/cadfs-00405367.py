import sand3d as s3d

MAJOR_RADIUS = 20.0
MINOR_RADIUS = 12.5
DEPTH = 2.0
SEGMENT_COUNT = 128

elliptical_extrusion = s3d.extrude("EllipticalExtrusion", s3d.ellipse(2 * MINOR_RADIUS, 2 * MAJOR_RADIUS), DEPTH)
