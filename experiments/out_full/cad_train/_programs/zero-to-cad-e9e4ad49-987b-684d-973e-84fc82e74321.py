import sand3d as s3d

OUTER_WIDTH = 20
OUTER_HEIGHT = 30
OUTER_LENGTH = 80
CUT_WIDTH = 16
CUT_HEIGHT = 2
CUT_LENGTH = 76

outer = s3d.box("Outer", OUTER_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
cavity = s3d.box("Cavity", CUT_LENGTH, CUT_WIDTH, CUT_HEIGHT)
cavity = s3d.at(cavity, x=-OUTER_LENGTH / 2 + CUT_LENGTH / 2, z=OUTER_HEIGHT / 2 - CUT_HEIGHT / 2)
s3d.cut(outer, cavity)