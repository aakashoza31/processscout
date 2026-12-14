import sand3d as s3d

X0 = -15.34
Y0 = 29.0
X1 = -7.64
Y1 = 29.0
X2 = 27.48
Y2 = -0.971
X3 = 24.24
Y3 = -4.77
EXTRUSION_DEPTH = 100.0

profile = s3d.poly([(X0, Y0), (X1, Y1), (X2, Y2), (X3, Y3)])
solid = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(solid, x=-(X0 + X2) / 2, y=-(Y1 + Y3) / 2)