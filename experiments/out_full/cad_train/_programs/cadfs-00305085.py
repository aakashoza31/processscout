import sand3d as s3d

X0 = -20.34
Y0 = 9.04
X1 = 6.95
Y1 = 22.61
X2 = 27.17
Y2 = 8.89
X3 = 37.57
Y3 = 7.16
X4 = 21.97
Y4 = -11.32
X5 = 11.25
Y5 = -2.27
X6 = -8.93
Y6 = -11.61
EXTRUSION_DEPTH = 152.4

profile = s3d.poly([(X0, Y0), (X1, Y1), (X2, Y2), (X3, Y3), (X4, Y4), (X5, Y5), (X6, Y6)])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, x=-(X0 + X3) / 2, y=-(Y6 + Y1) / 2)