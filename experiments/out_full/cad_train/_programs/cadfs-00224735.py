import sand3d as s3d

OUTER_MAJOR_RADIUS = 8.0
OUTER_MINOR_RADIUS = 4.5
INNER_RADIUS = 2.9591
THICKNESS = 0.762

washer = s3d.extrude("EllipticalWasher", s3d.ellipse(2 * OUTER_MINOR_RADIUS, 2 * OUTER_MAJOR_RADIUS), THICKNESS)
s3d.hole(washer, 2 * INNER_RADIUS)