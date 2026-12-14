import sand3d as s3d

OUTER_RADIUS = 2.286
INNER_RADIUS = 1.75
DEPTH = 5
CENTER_X = 7.88
CENTER_Y = -3.53

ring = s3d.extrude("ExtrudedRing", s3d.circle(OUTER_RADIUS * 2), DEPTH)
s3d.hole(ring, INNER_RADIUS * 2)
