import sand3d as s3d
OUTER_RADIUS = 65.0
INNER_RADIUS = 64.95
EXTRUDE_DEPTH = 50.0
annulus = s3d.tube("AnnularExtrusion", OUTER_RADIUS * 2, INNER_RADIUS * 2, EXTRUDE_DEPTH)