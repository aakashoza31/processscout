import sand3d as s3d
LEAF_LENGTH = 80.0
LEAF_WIDTH = 40.0
LEAF_THICKNESS = 8.0
KNUCKLE_RADIUS = 6.0
KNUCKLE_LENGTH = 12.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = LEAF_THICKNESS - 2.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0
RIB_SPACING = 20.0
MARGIN = 8.0
base = s3d.box("base_leaf", LEAF_LENGTH, LEAF_WIDTH, LEAF_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="all")
knuckle = s3d.at(s3d.cylinder("knuckle", 2 * KNUCKLE_RADIUS, KNUCKLE_LENGTH), z=LEAF_THICKNESS)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, LEAF_THICKNESS / 2), on=s3d.grid(4, 1, RIB_SPACING).move(x=-RIB_SPACING / 10), z=-LEAF_THICKNESS / 2)
s3d.join(base, knuckle, ribs)
s3d.hole(base, HOLE_DIAMETER, depth=2.0, on=[(LEAF_WIDTH / 4, 0), (-LEAF_WIDTH / 4, 0), (0, LEAF_WIDTH / 4), (0, -LEAF_WIDTH / 4)])
s3d.chamfer(base, CHAMFER_DISTANCE, edges="all", angle=45)
