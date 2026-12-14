import sand3d as s3d

X_LEFT = -431.42
Y_TOP = 2064.08
X_RIGHT = 3843.61
Y_BASE = -25.4
X_INNER = -20.9
DEPTH = 3.175

profile = s3d.poly([(X_LEFT, Y_TOP), (X_RIGHT, Y_BASE), (X_INNER, Y_BASE)])
part = s3d.extrude("TriangularExtrusion", profile, DEPTH)
s3d.at(part, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_TOP + Y_BASE) / 2)