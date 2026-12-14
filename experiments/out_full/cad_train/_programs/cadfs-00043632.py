import sand3d as s3d

OUTER_RADIUS = 4.7625
INNER_RADIUS = 2.2225
DEPTH = 6.35

ring = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_RADIUS * 2), DEPTH)
s3d.hole(ring, INNER_RADIUS * 2)
