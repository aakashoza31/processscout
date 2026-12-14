import sand3d as s3d

X_RADIUS = 0.15
Y_RADIUS = 0.05
EXTRUSION_DEPTH = 10.0
OFFSET_DISTANCE = 25.0

shape = s3d.extrude("EllipticalExtrusion", s3d.ellipse(2 * X_RADIUS, 2 * Y_RADIUS), EXTRUSION_DEPTH)
s3d.at(shape, z=0)
