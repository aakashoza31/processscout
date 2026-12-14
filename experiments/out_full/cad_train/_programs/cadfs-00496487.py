import sand3d as s3d

X_LEFT = -76.2
X_LEFT_INNER = -63.09
X_RIGHT_INNER = -28.65
X_RIGHT = -15.54
Y_FRONT = -75.74
Y_NOTCH = -54.1
Y_BACK = -23.93
EXTRUSION_DEPTH = 63.5
CUT_DEPTH = 25.4
CUT_Z_LOW = 20.08
CUT_Z_HIGH = 46.12

X_CENTRE = (X_LEFT + X_RIGHT) / 2
Y_CENTRE = (Y_FRONT + Y_BACK) / 2
profile = s3d.poly([
    (X_LEFT - X_CENTRE, Y_FRONT - Y_CENTRE),
    (X_RIGHT - X_CENTRE, Y_FRONT - Y_CENTRE),
    (X_RIGHT - X_CENTRE, Y_BACK - Y_CENTRE),
    (X_RIGHT_INNER - X_CENTRE, Y_BACK - Y_CENTRE),
    (X_RIGHT_INNER - X_CENTRE, Y_NOTCH - Y_CENTRE),
    (X_LEFT_INNER - X_CENTRE, Y_NOTCH - Y_CENTRE),
    (X_LEFT_INNER - X_CENTRE, Y_BACK - Y_CENTRE),
    (X_LEFT - X_CENTRE, Y_BACK - Y_CENTRE),
])
body = s3d.extrude("Feature_body", profile, EXTRUSION_DEPTH)
cutter = s3d.box("cut_tool", X_RIGHT - X_RIGHT_INNER, CUT_DEPTH, CUT_Z_HIGH - CUT_Z_LOW)
cutter = s3d.at(cutter,
    x=(X_RIGHT + X_RIGHT_INNER) / 2 - X_CENTRE,
    y=Y_BACK - CUT_DEPTH / 2 - Y_CENTRE,
    z=CUT_Z_LOW)
s3d.cut(body, cutter)