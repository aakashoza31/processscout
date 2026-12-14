import sand3d as s3d

OUTER_RADIUS = 55.5625
INNER_RADIUS = 12.7
THICKNESS = 6.35

ring = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
s3d.hole(ring, INNER_RADIUS * 2)