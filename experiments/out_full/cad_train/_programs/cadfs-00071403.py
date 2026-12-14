import sand3d as s3d

OUTER_RADIUS = 34.125
INNER_RADIUS = 25.75
EXTRUSION_DEPTH = 25

ring = s3d.extrude("ExtrudedAnnulus", s3d.circle(OUTER_RADIUS * 2), EXTRUSION_DEPTH)
s3d.hole(ring, INNER_RADIUS * 2)
