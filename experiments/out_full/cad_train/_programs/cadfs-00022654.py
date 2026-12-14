import sand3d as s3d
OUTER_DIAMETER = 12
BORE_DIAMETER = 2
DEPTH = 5.25

annulus = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_DIAMETER), DEPTH)
s3d.hole(annulus, BORE_DIAMETER)