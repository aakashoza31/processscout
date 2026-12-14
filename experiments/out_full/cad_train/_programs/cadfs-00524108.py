import sand3d as s3d

X0 = -117.75
Y0 = -27.24
X1 = -93.52
Y1 = 25.93
X2 = -36.94
Y2 = 19.41
X3 = -30.82
Y3 = -37.22
OFFSET_DISTANCE = 25.4
EXTRUSION_DEPTH = 153.416

CENTER_X = (X0 + X3) / 2
CENTER_Y = (Y1 + Y3) / 2
profile = s3d.poly([
    (X0 - CENTER_X, Y0 - CENTER_Y),
    (X1 - CENTER_X, Y1 - CENTER_Y),
    (X2 - CENTER_X, Y2 - CENTER_Y),
    (X3 - CENTER_X, Y3 - CENTER_Y),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)