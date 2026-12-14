import sand3d as s3d

LEAF_LENGTH = 80
LEAF_WIDTH = 30
THICKNESS_ROOT = 6
THICKNESS_TIP = 2
POCKET_LENGTH = 24
POCKET_DEPTH = 5
POCKET_WIDTH = 12
CHAMFER_SIZE = 0.5
PROJ_LENGTH = 15
PROJ_WIDTH = 12
PROJ_HEIGHT = 6

leaf = s3d.extrude("Leaf", s3d.poly([(0, 0), (LEAF_LENGTH, 0), (LEAF_LENGTH, THICKNESS_TIP), (0, THICKNESS_ROOT)]), LEAF_WIDTH)
leaf = s3d.at(leaf, x=-LEAF_LENGTH / 2, y=12.5, rx=90)
pocket = s3d.box("PocketCutter", POCKET_LENGTH, POCKET_WIDTH, POCKET_DEPTH + THICKNESS_ROOT)
pocket = s3d.at(pocket, x=0, y=12.5, z=-THICKNESS_ROOT)
leaf = s3d.cut(leaf, pocket)
projection = s3d.box("Projection", PROJ_WIDTH, PROJ_HEIGHT, PROJ_LENGTH)
projection = s3d.at(projection, x=LEAF_LENGTH / 2, y=14.5, z=0)
s3d.chamfer(projection, CHAMFER_SIZE)
s3d.join(leaf, projection)