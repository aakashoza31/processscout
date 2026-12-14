import sand3d as s3d

X_LEFT = -34.53
X_RIGHT = 11.0
X_INNER = -9.19
Y_BOTTOM = -30.08
Y_STEP = -16.05
Y_TOP = 0.0
EXTRUSION_DEPTH = 25.0
FILLET_RADIUS = 5.0

solid = s3d.extrude("ParametricSolid", s3d.poly([(X_LEFT, Y_TOP), (X_LEFT, Y_BOTTOM), (X_RIGHT, Y_BOTTOM), (X_RIGHT, Y_STEP), (X_INNER, Y_STEP), (X_INNER, Y_TOP)]), EXTRUSION_DEPTH)
s3d.fillet(solid, FILLET_RADIUS, edges="top")