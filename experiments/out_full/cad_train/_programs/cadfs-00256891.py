import sand3d as s3d

OUTER_RADIUS = 12.5
INNER_RADIUS = 1.425
EXTRUSION_DEPTH = 5

annulus = s3d.extrude("ExtrudedAnnulus", s3d.circle(OUTER_RADIUS * 2), EXTRUSION_DEPTH)
s3d.hole(annulus, INNER_RADIUS * 2)
