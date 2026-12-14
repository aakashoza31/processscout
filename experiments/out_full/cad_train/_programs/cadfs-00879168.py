import sand3d as s3d

X0 = 0.0
X1 = -20.0
X2 = -30.0
X3 = -40.0
X4 = -60.0
X5 = -70.0
X6 = -75.0
X7 = -85.0
X8 = -90.0
R1 = 5.0
R2 = 10.0
R3 = 8.0
R4 = 14.0
R5 = 5.0
R6 = 13.0
R7 = 4.0

profile = [(0, X0 + 90), (R1, X0 + 90), (R1, X1 + 90), (R2, X1 + 90), (R2, X2 + 90), (R3, X2 + 90), (R3, X3 + 90), (R4, X3 + 90), (R4, X4 + 90), (R5, X5 + 90), (R5, X6 + 90), (R6, X6 + 90), (R6, X7 + 90), (R7, X7 + 90), (R7, X8 + 90), (0, X8 + 90)]
shaft = s3d.revolve("RevolvedProfile", profile)
shaft = s3d.transform(shaft, x=-90, ry=90)