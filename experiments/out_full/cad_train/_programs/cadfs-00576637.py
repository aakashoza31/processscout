import sand3d as s3d

X_RIGHT = -79.32
X_LEFT = -99.32
X_INNER = -91.32
Y_BOTTOM = -71.49
Y_LOWER_STEP = -43.49
Y_MIDDLE_STEP = -18.49
Y_UPPER_STEP = 58.51
Y_TOP = 78.51
SHORT_DEPTH = 50.0
LONG_DEPTH = 120.0

X_CENTER = (X_RIGHT + X_LEFT) / 2
Y_CENTER = (Y_BOTTOM + Y_TOP) / 2
main_profile = s3d.poly([
    (X_RIGHT - X_CENTER, Y_TOP - Y_CENTER),
    (X_RIGHT - X_CENTER, Y_BOTTOM - Y_CENTER),
    (X_LEFT - X_CENTER, Y_BOTTOM - Y_CENTER),
    (X_LEFT - X_CENTER, Y_LOWER_STEP - Y_CENTER),
    (X_INNER - X_CENTER, Y_LOWER_STEP - Y_CENTER),
    (X_INNER - X_CENTER, Y_MIDDLE_STEP - Y_CENTER),
    (X_LEFT - X_CENTER, Y_MIDDLE_STEP - Y_CENTER),
    (X_LEFT - X_CENTER, Y_UPPER_STEP - Y_CENTER),
    (X_INNER - X_CENTER, Y_UPPER_STEP - Y_CENTER),
    (X_INNER - X_CENTER, Y_TOP - Y_CENTER),
])
main_body = s3d.extrude("MainExtrusion", main_profile, SHORT_DEPTH)
strip = s3d.extrude("ExtendedExtrusion", s3d.rect(X_RIGHT - X_INNER, Y_TOP - Y_BOTTOM), LONG_DEPTH)
strip = s3d.at(strip, x=(X_RIGHT + X_INNER) / 2 - X_CENTER)
s3d.join(main_body, strip)