import sand3d as s3d
import math

X_MIN = -32.52
X_MAX = 30.2
Y_MIN = -22.2
Y_MAX = 24.59
DEPTH = 25.0
DRAFT_ANGLE = 10.0

WIDTH = X_MAX - X_MIN
HEIGHT = Y_MAX - Y_MIN
CENTER_X = (X_MIN + X_MAX) / 2
CENTER_Y = (Y_MIN + Y_MAX) / 2
part = s3d.extrude("DraftedExtrusion", s3d.rect(WIDTH, HEIGHT), DEPTH, taper=-DRAFT_ANGLE)
part = s3d.at(part, x=CENTER_X, y=CENTER_Y)