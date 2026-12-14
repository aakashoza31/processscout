import sand3d as s3d

DIAMETER = 29.0
LENGTH = 600.0
FILLET_RADIUS = 5.0

rod = s3d.cylinder("FilletedRod", DIAMETER, LENGTH)
s3d.fillet(rod, FILLET_RADIUS, edges="top bottom")