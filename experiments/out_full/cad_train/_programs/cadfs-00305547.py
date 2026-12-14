import sand3d as s3d

WIDTH = 100.0
HEIGHT = 100.0
DEPTH = 100.0
CHAMFER_WIDTH = 25.0

block = s3d.extrude("Chamfered block", s3d.rect(WIDTH, HEIGHT, chamfer=CHAMFER_WIDTH), DEPTH)
CUT_TRIANGLE = [(-20.85, 17.30), (-10.51, -25.60), (23.15, 11.74)]
cutter = s3d.extrude("Triangular cutter", s3d.poly(CUT_TRIANGLE), DEPTH + 2.0)
cutter = s3d.at(cutter, z=-1.0)
s3d.cut(block, cutter)