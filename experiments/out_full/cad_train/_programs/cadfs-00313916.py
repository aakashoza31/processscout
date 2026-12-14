import sand3d as s3d
OUTER_RADIUS = 2.25
INNER_RADIUS = 1.6
EXTRUSION_DEPTH = 2.5
OFFSET_DISTANCE = 25.0
ring = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_RADIUS * 2), EXTRUSION_DEPTH)
s3d.hole(ring, INNER_RADIUS * 2)
