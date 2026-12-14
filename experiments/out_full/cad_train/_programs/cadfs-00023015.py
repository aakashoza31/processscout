import sand3d as s3d
OUTER_DIAMETER = 127.0
INNER_DIAMETER = 63.5
DEPTH = 63.5

annulus = s3d.extrude("ExtrudedAnnulus", s3d.circle(OUTER_DIAMETER), DEPTH)
s3d.hole(annulus, INNER_DIAMETER)
s3d.at(annulus, z=-DEPTH / 2)