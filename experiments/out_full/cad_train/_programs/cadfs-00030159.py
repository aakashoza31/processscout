import sand3d as s3d

RADIUS = 6.35
LENGTH = 152.4
FILLET_RADIUS = 5.08

body = s3d.cylinder("FilletedExtrusion", RADIUS * 2, LENGTH)
s3d.fillet(body, FILLET_RADIUS, edges="top bottom")