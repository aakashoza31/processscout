import sand3d as s3d

OUTER_MAJOR_RADIUS = 7.5
OUTER_MINOR_RADIUS = 3.5
HOLE_RADIUS = 2.9591
THICKNESS = 0.762

washer = s3d.extrude("Elliptical washer", s3d.ellipse(OUTER_MINOR_RADIUS * 2, OUTER_MAJOR_RADIUS * 2), THICKNESS)
s3d.hole(washer, HOLE_RADIUS * 2)
