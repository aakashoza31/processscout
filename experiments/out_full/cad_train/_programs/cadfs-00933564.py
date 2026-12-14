import sand3d as s3d

MAJOR_RADIUS = 13.0
MINOR_RADIUS = 7.5
EXTRUSION_DEPTH = 12.0
OFFSET_DISTANCE = 25.0

elliptical_extrusion = s3d.extrude("EllipticalExtrusion", s3d.ellipse(2 * MAJOR_RADIUS, 2 * MINOR_RADIUS), EXTRUSION_DEPTH)