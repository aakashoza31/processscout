import sand3d as s3d
import math

X_LEFT = -71.58
X_RIGHT = 75.43
Y_BOTTOM = 55.67
Y_TOP = -39.52
PLATE_START = 25.4
BLOCK_DEPTH = 25.4
PLATE_DEPTH = 106.426
PLATE_THICKNESS = 0.01

WIDTH = X_RIGHT - X_LEFT
HEIGHT = Y_BOTTOM - Y_TOP
DIAGONAL = math.sqrt(WIDTH ** 2 + HEIGHT ** 2)
ANGLE = math.degrees(math.atan2(Y_TOP - Y_BOTTOM, WIDTH))

block = s3d.at(s3d.box("Rectangular extrusion", WIDTH, HEIGHT, BLOCK_DEPTH), z=0)
plate = s3d.extrude("Diagonal extrusion", s3d.rect(DIAGONAL, PLATE_THICKNESS), PLATE_DEPTH)
plate = s3d.at(plate, rz=ANGLE)
s3d.join(block, plate)