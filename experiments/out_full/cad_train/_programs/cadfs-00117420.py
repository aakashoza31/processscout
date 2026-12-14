import sand3d as s3d

OUTER_RADIUS = 25.4
INNER_RADIUS = 1.5
DEPTH = 63.5
SEGMENT_COUNT = 128

annulus = s3d.extrude("ExtrudedConcentricCircles", s3d.circle(OUTER_RADIUS * 2), DEPTH)
s3d.hole(annulus, INNER_RADIUS * 2)
