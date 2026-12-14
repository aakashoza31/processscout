import sand3d as s3d

X_A = -62.96
Y_A = 20.86
X_B = -7.51
Y_B = -31.41
X_C = 10.44
Y_C = -31.11
X_D = -63.26
Y_D = 38.81
EXTRUSION_DEPTH = 76.2

# The source sketch's four outline corners, in perimeter order.
OUTLINE_POINTS = [(X_A, Y_A), (X_B, Y_B), (X_C, Y_C), (X_D, Y_D)]
part = s3d.extrude("ExtrudedSketch", s3d.poly(OUTLINE_POINTS), EXTRUSION_DEPTH)
s3d.at(part, x=-(min(X_A, X_B, X_C, X_D) + max(X_A, X_B, X_C, X_D)) / 2, y=-(min(Y_A, Y_B, Y_C, Y_D) + max(Y_A, Y_B, Y_C, Y_D)) / 2)