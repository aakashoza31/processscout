import sand3d as s3d

MAJOR_RADIUS = 44.45
MINOR_RADIUS = 31.75
EXTRUSION_DEPTH = 6.35

plate = s3d.extrude("EllipticalExtrusion", s3d.ellipse(2 * MINOR_RADIUS, 2 * MAJOR_RADIUS), EXTRUSION_DEPTH)