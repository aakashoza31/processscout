import sand3d as s3d

X_MIN = -50
X_MAX = 0
Y_MIN = 0
Y_MAX = 20
EXTRUSION_OFFSET = 25
EXTRUSION_DEPTH = 20
FILLET_RADIUS = (Y_MAX - Y_MIN) / 2

part = s3d.extrude("FilletedExtrusion", s3d.rect(X_MAX - X_MIN, Y_MAX - Y_MIN, r=FILLET_RADIUS), EXTRUSION_DEPTH)
part = s3d.at(part, x=(X_MIN + X_MAX) / 2, y=(Y_MIN + Y_MAX) / 2, z=EXTRUSION_OFFSET)