import sand3d as s3d
OUTER_RADIUS = 3.5
INNER_RADIUS = 1.65
DEPTH = 2
SEGMENT_COUNT = 96

annulus = s3d.extrude("AnnularSolid", s3d.circle(OUTER_RADIUS * 2), DEPTH)
s3d.hole(annulus, INNER_RADIUS * 2)
