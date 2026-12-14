import sand3d as s3d

X_MIN = -28.3
X_MAX = 22.5
Y_MIN = -25.52
Y_MAX = 50.68
HEIGHT = 28.448
CHAMFER_WIDTH = 5.08

WIDTH = X_MAX - X_MIN
DEPTH = Y_MAX - Y_MIN
BLOCK = s3d.extrude("ChamferedBlock", s3d.rect(WIDTH, DEPTH), HEIGHT, taper=0)
s3d.chamfer(BLOCK, CHAMFER_WIDTH, edges="top")