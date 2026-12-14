import sand3d as s3d
LEAF_LENGTH = 80.0
LEAF_WIDTH = 20.0
LEAF_THICKNESS = 5.0
STEP_OFFSET = 10.0
STEP_WIDTH = 30.0
STEP_HEIGHT = 8.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
NUM_HOLES = 5
FILLET_RADIUS = 1.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 5.0
RIB_SPACING = 10.0
EDGE_MARGIN = 4.0
RIDGE_WIDTH = 2.0
RIDGE_THICKNESS = 0.5
leaf = s3d.extrude("Leaf", s3d.poly([(-40,-14),(40,-14),(40,6),(0,6),(0,14),(-30,14),(-30,6),(-40,6)]), LEAF_THICKNESS)
s3d.hole(leaf, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING).move(x=-15, y=10))
channel_a = s3d.at(s3d.box("rib recess", LEAF_LENGTH-2*EDGE_MARGIN, RIB_WIDTH, RIB_HEIGHT), x=-5, y=-10)
channel_b = s3d.at(s3d.box("rib recess", LEAF_LENGTH-2*EDGE_MARGIN, RIB_WIDTH, RIB_HEIGHT), x=5, y=-10)
s3d.cut(leaf, channel_a, channel_b)
ridge = s3d.at(s3d.box("ridge", STEP_WIDTH, RIDGE_WIDTH, RIDGE_THICKNESS), x=-15, y=10, z=LEAF_THICKNESS)
s3d.join(leaf, ridge)