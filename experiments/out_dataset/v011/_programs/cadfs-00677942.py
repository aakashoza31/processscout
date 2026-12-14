import sand3d as s3d

OUTER_RADIUS = 762
INNER_RADIUS = 749.3
EXTRUSION_DEPTH = 2438.4
START_OFFSET = 25.4

annulus = s3d.extrude("ExtrudedAnnulus", s3d.circle(OUTER_RADIUS * 2), EXTRUSION_DEPTH)
s3d.hole(annulus, INNER_RADIUS * 2)
s3d.at(annulus, z=START_OFFSET)