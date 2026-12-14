import sand3d as s3d

X_A = -47.06
Y_A = -34.09
X_B = -38.15
Y_TOP = 24.14
X_C = -15.78
X_D = 0
Y_D = -35.33
X_E = 17.51
Y_F = 6.32
X_G = -11.05
DEPTH = 47.244

profile = s3d.poly([(X_A, Y_A), (X_B, Y_TOP), (X_E, Y_TOP), (X_E, Y_F), (X_G, Y_F), (X_D, Y_D)])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)
s3d.at(part, x=-(X_A + X_E) / 2, y=-(Y_A + Y_TOP) / 2)