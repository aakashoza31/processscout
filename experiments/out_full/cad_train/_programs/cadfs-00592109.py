import sand3d as s3d

OUTER_RADIUS = 0.4064
INNER_RADIUS = 0.257
TUBE_LENGTH = 50.8
CUT_DEPTH = 25.4
TRIANGLE_X0 = -50.88
TRIANGLE_Z0 = 0.556
TRIANGLE_X1 = -50.88
TRIANGLE_Z1 = -0.938
TRIANGLE_X2 = -47.51
TRIANGLE_Z2 = 0.574

tube = s3d.at(s3d.tube("AnnularTube", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, TUBE_LENGTH), ry=90, x=-TUBE_LENGTH / 2, z=OUTER_RADIUS)
profile = s3d.poly([(TRIANGLE_X0 + TUBE_LENGTH / 2, TRIANGLE_Z0 + OUTER_RADIUS), (TRIANGLE_X1 + TUBE_LENGTH / 2, TRIANGLE_Z1 + OUTER_RADIUS), (TRIANGLE_X2 + TUBE_LENGTH / 2, TRIANGLE_Z2 + OUTER_RADIUS)])
cutter = s3d.extrude("CuttingPrism", profile, CUT_DEPTH, both=True, on=s3d.Frame((0, 0, 0), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.cut(tube, cutter)