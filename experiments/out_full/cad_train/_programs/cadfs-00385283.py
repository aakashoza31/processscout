import sand3d as s3d

LEFT_X = -19.86
RIGHT_X = 20.14
SHOULDER_Y = 44.79
TOP_LEFT_X = -9.99
TOP_RIGHT_X = 10.21
TOP_Y = 54.21
HOLE_CENTER_X = 0.0
HOLE_CENTER_Y = 37.95
HOLE_RADIUS = 5.56
DEPTH = 21.9964

WIDTH = RIGHT_X - LEFT_X
HEIGHT_Y = TOP_Y

body = s3d.extrude("ParametricSolid", s3d.poly([
    (LEFT_X, 0.0),
    (RIGHT_X, 0.0),
    (RIGHT_X, SHOULDER_Y),
    (TOP_RIGHT_X, TOP_Y),
    (TOP_LEFT_X, TOP_Y),
    (LEFT_X, SHOULDER_Y),
]), DEPTH)
s3d.hole(body, 2 * HOLE_RADIUS, on=(HOLE_CENTER_X, HOLE_CENTER_Y))
s3d.at(body, x=-(LEFT_X + RIGHT_X) / 2, y=-TOP_Y / 2)