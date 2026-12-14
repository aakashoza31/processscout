import sand3d as s3d
X_LEFT = 0.0
X_INNER = 5.0
X_STEP = 30.0
X_OUTER = 60.0
X_RETURN = 35.0
Z_TOP = 60.0
Z_LOWER_STEP = 37.5
Z_UPPER_STEP = 32.5
Z_BOTTOM = -5.0
DEPTH = 25.0
profile = s3d.poly([
    (X_LEFT - X_OUTER / 2, Z_TOP - Z_BOTTOM),
    (X_INNER - X_OUTER / 2, Z_TOP - Z_BOTTOM),
    (X_INNER - X_OUTER / 2, -Z_BOTTOM),
    (X_STEP - X_OUTER / 2, -Z_BOTTOM),
    (X_STEP - X_OUTER / 2, Z_LOWER_STEP - Z_BOTTOM),
    (X_OUTER - X_OUTER / 2, Z_LOWER_STEP - Z_BOTTOM),
    (X_OUTER - X_OUTER / 2, Z_UPPER_STEP - Z_BOTTOM),
    (X_RETURN - X_OUTER / 2, Z_UPPER_STEP - Z_BOTTOM),
    (X_RETURN - X_OUTER / 2, 0),
    (X_LEFT - X_OUTER / 2, 0),
])
solid = s3d.extrude("ParametricSolid", profile, DEPTH)
s3d.at(solid, y=DEPTH / 2, rx=90)