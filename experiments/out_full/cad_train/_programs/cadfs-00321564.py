import sand3d as s3d
EXTRUSION_DEPTH = 15
CUT_DEPTH = 25
CUT_WIDTH = 10
CUT_FRONT_OFFSET = 2
CUT_BACK_OFFSET = 2
X0 = 0
X1 = 5
X2 = 12
X3 = 20
X4 = 30
Z0 = 0
Z_RECESS = 2
Z_TOP = 20
Z_SHOULDER = 7
body = s3d.extrude("ParametricBody", s3d.poly([(X0, Z0), (X0, Z_TOP), (X2, Z_TOP), (X4, Z_SHOULDER), (X4, Z0), (X3, Z0), (X3, Z_RECESS), (X1, Z_RECESS), (X1, Z0)]), EXTRUSION_DEPTH)
s3d.transform(body, x=-(X0 + X4) / 2, rx=90)
cutter = s3d.box("ThroughCut", CUT_WIDTH, EXTRUSION_DEPTH - CUT_FRONT_OFFSET - CUT_BACK_OFFSET, Z_TOP + 2 * CUT_DEPTH)
s3d.at(cutter, x=(X3 + X4) / 2 - (X0 + X4) / 2, y=-(EXTRUSION_DEPTH - CUT_FRONT_OFFSET - CUT_BACK_OFFSET) / 2 - CUT_FRONT_OFFSET, z=-CUT_DEPTH)
s3d.cut(body, cutter)
