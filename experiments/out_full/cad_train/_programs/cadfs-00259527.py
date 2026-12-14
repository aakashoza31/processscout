import sand3d as s3d
X_RIGHT = -28.14
X_LOWER_LEFT = X_RIGHT - 9.5
X_OUTER_LEFT = X_LOWER_LEFT - 1.5
X_INNER_UPPER = X_RIGHT - 1.5
Y_BOTTOM = 9.16
Y_MIDDLE = Y_BOTTOM + 20.0
Y_OUTER_TOP = Y_BOTTOM + 21.5
Y_TOP = Y_BOTTOM + 30.0
EXTRUSION_DEPTH = 500.0
profile = s3d.poly([(5.5, 15), (5.5, 5), (-4, 5), (-4, -15), (-5.5, -15), (-5.5, 6.5), (4, 6.5), (4, 15)])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)