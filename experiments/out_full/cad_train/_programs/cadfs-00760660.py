import sand3d as s3d

RADIUS = 15
DEPTH = 25
FILLET_RADIUS = 2

part = s3d.cylinder("FilletedCylinder", 2 * RADIUS, DEPTH)
s3d.fillet(part, FILLET_RADIUS, edges="top bottom")
s3d.at(part, x=-DEPTH / 2, z=RADIUS, ry=90)
