import sand3d as s3d

OUTER_RADIUS = 55.0
INNER_RADIUS = 51.8
EXTRUSION_DEPTH = 3.0

ring = s3d.extrude("Annular solid", s3d.circle(OUTER_RADIUS * 2), EXTRUSION_DEPTH)
s3d.hole(ring, INNER_RADIUS * 2)
