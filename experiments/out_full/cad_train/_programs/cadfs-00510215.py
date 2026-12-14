import sand3d as s3d

X_MIN = -47.13
X_MAX = 28.08
Y_MIN = -7.75
Y_MAX = 50.64
DEPTH = 80.772
CORNER_RADIUS = 5.08

WIDTH = X_MAX - X_MIN
HEIGHT = Y_MAX - Y_MIN

s3d.extrude("RoundedExtrusion", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), DEPTH)