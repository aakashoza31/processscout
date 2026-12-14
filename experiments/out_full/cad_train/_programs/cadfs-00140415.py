import sand3d as s3d

OUTER_RADIUS = 35
INNER_RADIUS = 24
EXTRUSION_DEPTH = 4

ring = s3d.extrude("ExtrudedRing", s3d.circle(OUTER_RADIUS * 2), EXTRUSION_DEPTH)
s3d.hole(ring, INNER_RADIUS * 2)