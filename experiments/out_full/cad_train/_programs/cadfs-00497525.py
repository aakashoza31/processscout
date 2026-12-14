import sand3d as s3d

X_MIN = -45.07
X_MAX = 47.95
Y_MIN = -27.55
Y_MAX = 28.34
EXTRUSION_DEPTH = 50.8
FILLET_RADIUS = 5.08

WIDTH = X_MAX - X_MIN
DEPTH = Y_MAX - Y_MIN
plate = s3d.box("ExtrudedRectangle", WIDTH, DEPTH, EXTRUSION_DEPTH)
plate = s3d.at(plate, y=(Y_MIN + Y_MAX) / 2)
plate = s3d.fillet(plate, FILLET_RADIUS, edges="side")