import sand3d as s3d

BASE_X1 = -50.78
BASE_Y1 = -33.45
BASE_X2 = -0.0324
BASE_Y2 = 54.56
BASE_X3 = 50.82
BASE_Y3 = -33.4
LOFT_HEIGHT = 152.4

base = s3d.poly([(BASE_X1, BASE_Y1), (BASE_X2, BASE_Y2), (BASE_X3, BASE_Y3)])
tip = s3d.at(s3d.poly([(0, 0), (0.001, 0), (0, 0.001)]), on=s3d.Frame((0, 0, LOFT_HEIGHT)))
shape = s3d.loft("LoftedTriangle", base, tip)
s3d.at(shape, x=-0.0162, y=-10.55)