import sand3d as s3d

OUTER_RADIUS = 39.37
INNER_RADIUS = 34.925
DEPTH = 22.86

ring = s3d.extrude("AnnularExtrusion", s3d.circle(2 * OUTER_RADIUS), DEPTH)
s3d.hole(ring, 2 * INNER_RADIUS)
