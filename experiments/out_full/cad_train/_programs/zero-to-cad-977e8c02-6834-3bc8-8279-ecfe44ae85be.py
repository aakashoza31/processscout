import sand3d as s3d

BASE_WIDTH = 70.0
BASE_DEPTH = 20.0
BASE_THICKNESS = 4.0
LEAF_LENGTH = 60.0
LEAF_WIDTH = 6.0
LEAF_THICKNESS = 2.0
HOLE_OFFSET_ALONG = 30.0
HOLE_OFFSET_ACROSS = 3.0
HOLE_DIAMETER = 3.5
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5

x_shift = -(LEAF_LENGTH - BASE_WIDTH / 2) / 2
base = s3d.at(s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=FILLET_RADIUS), BASE_THICKNESS), x=x_shift)
leaf_profile = s3d.poly([(0, 0), (LEAF_LENGTH - LEAF_WIDTH / 2, 0), (LEAF_LENGTH, LEAF_WIDTH / 2), (LEAF_LENGTH - LEAF_WIDTH / 2, LEAF_WIDTH), (0, LEAF_WIDTH)], fillet=FILLET_RADIUS)
leaf = s3d.extrude("Leaf", leaf_profile, LEAF_THICKNESS)
leaf = s3d.at(leaf, x=x_shift, z=BASE_THICKNESS)
base = s3d.join(base, leaf)
s3d.hole(base, HOLE_DIAMETER, on=(HOLE_OFFSET_ALONG + x_shift, HOLE_OFFSET_ACROSS))