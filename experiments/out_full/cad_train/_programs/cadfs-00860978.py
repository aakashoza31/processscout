import sand3d as s3d
MAJOR_RADIUS = 30.96
MINOR_RADIUS = 13.75
EXTRUSION_DEPTH = 4
OFFSET_DISTANCE = 25
SEGMENT_COUNT = 128
elliptical_extrusion = s3d.extrude("EllipticalExtrusion", s3d.ellipse(2 * MAJOR_RADIUS, 2 * MINOR_RADIUS), EXTRUSION_DEPTH)
