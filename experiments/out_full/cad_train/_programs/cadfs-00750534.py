import sand3d as s3d

MAJOR_RADIUS = 44.91
MINOR_RADIUS = 23.29
PLATE_THICKNESS = 9.525

plate = s3d.extrude("Elliptical plate", s3d.ellipse(2 * MAJOR_RADIUS, 2 * MINOR_RADIUS), PLATE_THICKNESS)