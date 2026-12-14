import sand3d as s3d

HALF_WIDTH = 508.0
HALF_HEIGHT = 9.525
DEPTH = 219.075
CUT_START = 178.59
CUT_EXTENT = 508.0
CUT_LOW_A = -89.59
CUT_HIGH_A = 47.64
CUT_LOW_B = -137.09
CUT_HIGH_B = 58.2
CUT_DEPTH = 1143.0
HOLE_OUTER = 103.1875
HOLE_INNER = 79.375
HOLE_SIDE = 91.28
HOLE_Z_CENTER = 209.55
HOLE_Z_LOW = 196.85
HOLE_RADIUS = 0.794
HOLE_DEPTH = 25.4

plate = s3d.box("Plate", 2 * HALF_WIDTH, 2 * HALF_HEIGHT, DEPTH)
right_cut = s3d.at(s3d.box("RightEndCut", CUT_EXTENT, CUT_HIGH_A - CUT_LOW_A, CUT_DEPTH), x=CUT_START + CUT_EXTENT / 2, y=(CUT_LOW_A + CUT_HIGH_A) / 2, z=DEPTH / 2 - CUT_DEPTH / 2)
left_cut = s3d.at(s3d.box("LeftEndCut", CUT_EXTENT, CUT_HIGH_B - CUT_LOW_B, CUT_DEPTH), x=-CUT_START - CUT_EXTENT / 2, y=(CUT_LOW_B + CUT_HIGH_B) / 2, z=DEPTH / 2 - CUT_DEPTH / 2)
s3d.cut(plate, right_cut, left_cut)
front = s3d.Frame((0, -HALF_HEIGHT, 0), normal=(0, -1, 0), up=(0, 0, 1))
s3d.hole(plate, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=[front.move(x=-HOLE_SIDE, z=HOLE_Z_LOW), front.move(x=-HOLE_OUTER, z=HOLE_Z_CENTER), front.move(x=-HOLE_INNER, z=HOLE_Z_CENTER), front.move(x=HOLE_SIDE, z=HOLE_Z_LOW), front.move(x=HOLE_OUTER, z=HOLE_Z_CENTER), front.move(x=HOLE_INNER, z=HOLE_Z_CENTER)])