import sand3d as s3d

LEAF_LENGTH = 80
LEAF_WIDTH = 40
LEAF_THICKNESS = 6
RIB_WIDTH = 10
RIB_HEIGHT = 12
HOLE_DIAMETER = 8
HOLE_DEPTH = LEAF_THICKNESS - 0.8
EDGE_GAP = 5
CHAMFER_SIZE = 0.5

leaf = s3d.at(s3d.box("Leaf", LEAF_WIDTH, LEAF_LENGTH, LEAF_THICKNESS), z=RIB_HEIGHT)
rib = s3d.box("Rib", RIB_WIDTH, LEAF_LENGTH, RIB_HEIGHT)
s3d.join(leaf, rib)
tab_y = LEAF_LENGTH / 2 - RIB_WIDTH / 2
tab = s3d.at(s3d.box("EndTab", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), y=tab_y, z=LEAF_THICKNESS + RIB_HEIGHT)
tab_top = tab.face("top")
s3d.join(leaf, tab)
hole_y = LEAF_LENGTH / 2 - EDGE_GAP - HOLE_DIAMETER / 2
cutter_depth = HOLE_DEPTH + CHAMFER_SIZE
s3d.hole(leaf, HOLE_DIAMETER, depth=cutter_depth / 2, on=[tab_top.move(x=-RIB_WIDTH / 2, y=hole_y - tab_y), tab_top.move(x=RIB_WIDTH / 2, y=hole_y - tab_y)])
s3d.chamfer(leaf, CHAMFER_SIZE, edges="all")