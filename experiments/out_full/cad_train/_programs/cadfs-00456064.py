import sand3d as s3d

X_MIN = -102.62
X_MAX = 27.66
Y_MIN = -43.85
Y_MAX = 86.43
EXTRUSION_DEPTH = 25.0
CHAMFER_WIDTH = 10.0
CHAMFER_ANGLE_DEGREES = 70.0

block = s3d.extrude("Extruded rectangle", s3d.rect(X_MAX - X_MIN, Y_MAX - Y_MIN), EXTRUSION_DEPTH)