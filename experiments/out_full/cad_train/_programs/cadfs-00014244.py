import sand3d as s3d
OUTER_DIAMETER = 25.4
HEIGHT = 20.32
FILLET_RADIUS = 2.54
body = s3d.cylinder("FilletedCylinder", OUTER_DIAMETER, HEIGHT)
s3d.fillet(body, FILLET_RADIUS, edges="top")