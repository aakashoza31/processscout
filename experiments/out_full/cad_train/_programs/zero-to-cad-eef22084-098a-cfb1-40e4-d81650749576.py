import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 50.0
LEAF_THICKNESS = 8.0
HINGE_PIN_DIAMETER = 10.0
HINGE_PIN_OFFSET = 15.0
HOLE_DIAMETER = 6.0
HOLE_CIRCLE_DIAMETER = 40.0
EDGE_CHAMFER = 1.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 2.0
RIB_SPACING = 10.0

leaf = s3d.extrude("Leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH, chamfer=EDGE_CHAMFER), LEAF_THICKNESS)
rib_count = int((LEAF_LENGTH - 2 * HINGE_PIN_OFFSET) // (RIB_WIDTH + RIB_SPACING))
first_rib_x = -LEAF_LENGTH / 2 + HINGE_PIN_OFFSET + RIB_WIDTH / 2
rib_centres = [first_rib_x + i * (RIB_WIDTH + RIB_SPACING) for i in range(rib_count)]
ribs = [s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_THICKNESS), x=x, z=LEAF_THICKNESS) for x in rib_centres]
s3d.join(leaf, ribs)
s3d.hole(leaf, HINGE_PIN_DIAMETER, on=(-LEAF_LENGTH / 2 + HINGE_PIN_OFFSET, 0))
s3d.hole(leaf, HOLE_DIAMETER, on=s3d.ring(8, HOLE_CIRCLE_DIAMETER / 2))