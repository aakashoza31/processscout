import sand3d as s3d
AXIS_X = -13.79
X0 = -72.24
Y0 = 26.14
X1 = -84.88
Y1 = 4.22
X2 = -109.9
Y2 = 0.436
X3 = -128.45
Y3 = 17.64
X4 = -126.58
Y4 = 42.87
X5 = -105.68
Y5 = 57.13
X6 = -81.49
Y6 = 49.69
PROFILE = [(AXIS_X - X0, Y0), (AXIS_X - X1, Y1), (AXIS_X - X2, Y2), (AXIS_X - X3, Y3), (AXIS_X - X4, Y4), (AXIS_X - X5, Y5), (AXIS_X - X6, Y6)]
part = s3d.revolve("RevolvedProfile", PROFILE)
part = s3d.transform(part, y=(Y0 + Y5) / 2, z=max(AXIS_X - X for X in [X0, X1, X2, X3, X4, X5, X6]), rx=90)