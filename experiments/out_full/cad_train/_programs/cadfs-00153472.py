import sand3d as s3d

RADIUS = 1.3925
DEPTH = 6.0
FILLET_RADIUS = 0.3

part = s3d.cylinder("FilletedExtrusion", RADIUS * 2, DEPTH)
s3d.fillet(part, FILLET_RADIUS, edges="all")