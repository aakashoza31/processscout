import sand3d as s3d

X_LEFT = -23.13
X_RIGHT = 142.59
Y_BOTTOM = -67.7
Y_TOP = 21.37
HEIGHT = 25.4

WIDTH = X_RIGHT - X_LEFT
DEPTH = Y_TOP - Y_BOTTOM

block = s3d.box("ExtrudedBlock", WIDTH, DEPTH, HEIGHT)