import sand3d as s3d

X_LEFT = -55.55
X_INNER = -52.55
X_RIGHT = -7.55
Y_BOTTOM = -16.09
Y_SHOULDER = 30.91
Y_TOP = 33.91
EXTRUSION_DEPTH = 50.0

part = s3d.extrude("ParametricSolid", s3d.poly([(X_LEFT, Y_TOP), (X_LEFT, Y_BOTTOM), (X_INNER, Y_BOTTOM), (X_INNER, Y_SHOULDER), (X_RIGHT, Y_SHOULDER), (X_RIGHT, Y_TOP)]), EXTRUSION_DEPTH)
part = s3d.at(part, x=31.55, y=-8.91)
