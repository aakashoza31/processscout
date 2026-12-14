import sand3d as s3d

X_MIN = -70.65
X_MAX = 64.93
Y_MIN = -58.92
Y_MAX = 56.23
DEPTH = 20.02

plate = s3d.extrude("ExtrudedRectangle", s3d.rect(X_MAX - X_MIN, Y_MAX - Y_MIN), DEPTH)
