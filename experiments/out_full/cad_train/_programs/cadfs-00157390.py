import sand3d as s3d
OUTER_RADIUS = 127
INNER_RADIUS = 120.65
EXTRUSION_DEPTH = 127
annulus = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_RADIUS * 2), EXTRUSION_DEPTH)
s3d.hole(annulus, INNER_RADIUS * 2)