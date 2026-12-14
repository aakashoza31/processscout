import sand3d as s3d

LEAF_HEIGHT = 70
LEAF_THICKNESS = 10
LEAF_OUTER_RADIUS = 30
CENTRAL_OVAL_WIDTH = 15
CENTRAL_OVAL_HEIGHT = 10
GROOVE_DEPTH = 5
GROOVE_WIDTH = 8
CHAMFER_SIZE = 1

body_height = LEAF_HEIGHT - LEAF_THICKNESS
groove_inner_radius = LEAF_OUTER_RADIUS - GROOVE_DEPTH
leaf = s3d.at(s3d.cylinder("Leaf", 2 * LEAF_OUTER_RADIUS, body_height), z=LEAF_THICKNESS)
s3d.pocket(leaf, s3d.ellipse(CENTRAL_OVAL_WIDTH, CENTRAL_OVAL_HEIGHT), depth=LEAF_THICKNESS, on=leaf.face("bottom"))
groove_tool = s3d.at(s3d.tube("groove", 2 * LEAF_OUTER_RADIUS, 2 * groove_inner_radius, GROOVE_WIDTH), z=LEAF_HEIGHT / 2 - GROOVE_WIDTH / 2)
s3d.cut(leaf, groove_tool)
s3d.chamfer(leaf, CHAMFER_SIZE)