import sand3d as s3d

X0 = -13.7
X1 = -9.52
X2 = -5.02
Y0 = 23.25
Y1 = 11.48
Y2 = 11.37
Y3 = 17.57
Y4 = 15.26
Y5 = 11.03
Y6 = 10.81
Y7 = 12.31
X3 = -7.43
X4 = -12.09
X5 = -11.1
X6 = -9.49
EXTRUSION_DEPTH = 25

base_x = (X0 + X2) / 2
base_y = (Y0 + Y5) / 2
solid = s3d.box("Prism0", X1 - X0, Y0 - Y1, EXTRUSION_DEPTH)
solid = s3d.at(solid, x=(X0 + X1) / 2 - base_x, y=(Y0 + Y1) / 2 - base_y)
second = s3d.box("Prism1", X2 - X1, Y3 - Y2, EXTRUSION_DEPTH)
second = s3d.at(second, x=(X1 + X2) / 2 - base_x, y=(Y2 + Y3) / 2 - base_y)
third = s3d.box("Prism2", X3 - X4, Y4 - Y5, EXTRUSION_DEPTH)
third = s3d.at(third, x=(X3 + X4) / 2 - base_x, y=(Y4 + Y5) / 2 - base_y)
fourth = s3d.box("Prism3", X6 - X5, Y7 - Y6, EXTRUSION_DEPTH)
fourth = s3d.at(fourth, x=(X5 + X6) / 2 - base_x, y=(Y6 + Y7) / 2 - base_y)
s3d.join(solid, second, third, fourth)