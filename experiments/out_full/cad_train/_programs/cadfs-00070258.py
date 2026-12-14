import sand3d as s3d

OUTER_RADIUS = 61
INNER_RADIUS = 26
EXTRUSION_DEPTH = 57
FILLET_RADIUS = 10
SEGMENT_COUNT = 128

ring = s3d.tube("FilletedAnnularSolid", OUTER_RADIUS * 2, INNER_RADIUS * 2, EXTRUSION_DEPTH)
s3d.fillet(ring, FILLET_RADIUS, edges="top bottom")