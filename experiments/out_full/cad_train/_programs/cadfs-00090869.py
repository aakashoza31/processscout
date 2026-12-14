import sand3d as s3d
OUTER_DIAMETER = 11.0
HOLE_DIAMETER = 3.0
PART_DEPTH = 5.0
TRIANGLE_X0 = 0.0
TRIANGLE_Y0 = -2.04
TRIANGLE_X1 = -1.03
TRIANGLE_Y1 = -4.67
TRIANGLE_X2 = 1.81
TRIANGLE_Y2 = -4.46
body = s3d.extrude("AnnularBody", s3d.circle(OUTER_DIAMETER), PART_DEPTH)
s3d.hole(body, HOLE_DIAMETER)
triangle = s3d.extrude("TriangularCutter", s3d.poly([(TRIANGLE_X0, TRIANGLE_Y0), (TRIANGLE_X1, TRIANGLE_Y1), (TRIANGLE_X2, TRIANGLE_Y2)]), PART_DEPTH + 2)
s3d.cut(body, s3d.at(triangle, z=-1))