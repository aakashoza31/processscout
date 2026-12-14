import sand3d as s3d

X0 = -52.68
Y0 = 56.39
X1 = 65.17
Y1 = 65.69
X2 = 55.93
Y2 = -44.84
X3 = -79.44
Y3 = -33.52
EXTRUSION_DEPTH = 25.4
FILLET_RADIUS = 5.0

part = s3d.extrude("FilletedExtrusion", s3d.poly([(X0, Y0), (X1, Y1), (X2, Y2), (X3, Y3)]), EXTRUSION_DEPTH)
s3d.fillet(part, FILLET_RADIUS, edges="bottom")