import sand3d as s3d

X_LEFT = -41.74
X_RIGHT = -1.74
Y_BOTTOM = -16.92
Y_TOP = 13.08
Y_INNER = -1.92
X_DIAGONAL = -27.72
X_FLANGE = -37.72
Y_FLANGE = 15.4
LENGTH = 80.0

part = s3d.extrude("Bracket", s3d.poly([(X_LEFT, Y_TOP), (X_LEFT, Y_BOTTOM), (X_RIGHT, Y_BOTTOM), (X_RIGHT, Y_TOP), (X_DIAGONAL, Y_INNER), (X_FLANGE, Y_FLANGE)]), LENGTH)
s3d.hole(part, 6.0, depth=80.0, on=s3d.grid(1, 4, 0, 20).move(z=10))
s3d.hole(part, 8.0, depth=15.0, on=s3d.grid(1, 2, 0, 40).move(x=X_RIGHT, y=Y_TOP, z=20).turn(ry=90, rz=60))
s3d.chamfer(part, 5.0, edges="side", angle=30.0)