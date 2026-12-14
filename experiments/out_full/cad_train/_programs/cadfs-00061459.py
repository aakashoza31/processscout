import sand3d as s3d

DIAMETER = 254.0
LENGTH = 183.69
FILLET_RADIUS = 25.4

part = s3d.cylinder("FilletedExtrusion", DIAMETER, LENGTH)
s3d.fillet(part, FILLET_RADIUS, edges="top bottom")