import sand3d as s3d

X_LEFT = -57.2
X_INNER = -19.1
X_RIGHT = 25.99
Y_TOP = 19.34
Y_HOLE = -6.06
Y_BOTTOM = -31.46
HOLE_RADIUS = 6.35
EXTRUSION_DEPTH = 50.8

body = s3d.extrude("ExtrudedProfile", s3d.poly([(X_LEFT, Y_TOP), (X_INNER, Y_TOP), (X_RIGHT, Y_HOLE), (X_RIGHT, Y_BOTTOM), (X_LEFT, Y_BOTTOM)]), EXTRUSION_DEPTH)
s3d.hole(body, 2 * HOLE_RADIUS, on=(X_INNER, Y_HOLE))