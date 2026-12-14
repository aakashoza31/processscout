import sand3d as s3d

BASE_WIDTH = 60.0
BASE_DEPTH = 30.0
BASE_HEIGHT = 5.0
BASE_CORNER_RADIUS = 3.0
LEAF_HEIGHT = 30.0
LEAF_WIDTH = 50.0
LEAF_THICKNESS = 8.0
EMBED_DEPTH = 0.5
FILLET_RADIUS = 0.8
HINGE_PIN_DIAMETER = 6.0
SPLIT_GAP_WIDTH = 4.0
SPLIT_GAP_OFFSET = 12.0

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=BASE_CORNER_RADIUS), BASE_HEIGHT)
s3d.hole(base, HINGE_PIN_DIAMETER, on=(0, -BASE_DEPTH / 2))
leaf = s3d.extrude("leaf", s3d.rect(LEAF_WIDTH, LEAF_THICKNESS), LEAF_HEIGHT)
s3d.fillet(leaf, FILLET_RADIUS)
leaf = s3d.at(leaf, y=BASE_DEPTH / 2 + LEAF_THICKNESS / 2, z=BASE_HEIGHT - EMBED_DEPTH)
s3d.join(base, leaf)
split_cutter = s3d.cylinder("split cutter", SPLIT_GAP_WIDTH, LEAF_HEIGHT + EMBED_DEPTH)
split_cutter = s3d.at(split_cutter, x=SPLIT_GAP_OFFSET, y=BASE_DEPTH / 2 + LEAF_HEIGHT + EMBED_DEPTH, z=BASE_HEIGHT - EMBED_DEPTH, rx=90)
s3d.cut(base, split_cutter)