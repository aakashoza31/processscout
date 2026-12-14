import sand3d as s3d

R0_W = 75.03
R0_D = 46.32
R0_X = 21.44
R0_Y = -26.48
R1_W = 54.42
R1_D = 64.84
R1_X = -16.89
R1_Y = 10.34
R2_W = 142.19
R2_D = 12.97
R2_X = -28.81
R2_Y = 18.21
DEPTH = 50.8

solid = s3d.box("solid", R0_W, R0_D, DEPTH)
solid = s3d.at(solid, x=R0_X, y=R0_Y)
prism1 = s3d.at(s3d.box("prism1", R1_W, R1_D, DEPTH), x=R1_X, y=R1_Y)
prism2 = s3d.at(s3d.box("prism2", R2_W, R2_D, DEPTH), x=R2_X, y=R2_Y)
s3d.join(solid, prism1, prism2)
s3d.at(solid, x=20.98, y=3.56)