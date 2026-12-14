import sand3d as s3d

MAJOR_RADIUS = 34.925
MINOR_RADIUS = 25.4
THICKNESS = 3.175
SEGMENT_COUNT = 128

plate = s3d.extrude("Elliptical plate", s3d.ellipse(MAJOR_RADIUS * 2, MINOR_RADIUS * 2), THICKNESS)
