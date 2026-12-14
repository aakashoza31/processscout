import sand3d as s3d

X_MIN = -32.7
X_MAX = 33.6
Y_MIN = -21.45
Y_MAX = 21.75
EXTRUDE_DEPTH = 80
FILLET_RADIUS = 5

width = X_MAX - X_MIN
height = Y_MAX - Y_MIN
body = s3d.extrude("body", s3d.rect(width, height), EXTRUDE_DEPTH)
s3d.chamfer(body, FILLET_RADIUS, edges="top")