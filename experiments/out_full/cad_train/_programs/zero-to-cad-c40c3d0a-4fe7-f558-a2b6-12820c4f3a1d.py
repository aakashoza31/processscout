import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
TAB_WIDTH = 6.0
TAB_HEIGHT = 12.0
THICKNESS = 1

leaf = s3d.extrude("leaf", s3d.poly([
    (-LEAF_WIDTH / 2, -LEAF_LENGTH / 2),
    (LEAF_WIDTH / 2, -LEAF_LENGTH / 2),
    (LEAF_WIDTH / 2, -TAB_HEIGHT / 2),
    (LEAF_WIDTH / 2 + TAB_WIDTH, 0),
    (LEAF_WIDTH / 2, TAB_HEIGHT / 2),
    (LEAF_WIDTH / 2, LEAF_LENGTH / 2),
    (-LEAF_WIDTH / 2, LEAF_LENGTH / 2),
]), THICKNESS)