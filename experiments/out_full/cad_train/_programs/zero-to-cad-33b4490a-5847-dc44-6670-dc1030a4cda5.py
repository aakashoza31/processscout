import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 8.0
POCKET_LENGTH = 40.0
POCKET_OUTER_WIDTH = 20.0
POCKET_INNER_WIDTH = 12.0
POCKET_STEP1_DEPTH = 2.0
POCKET_STEP2_DEPTH = 2.0
PILOT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0
RIB_LENGTH = 30.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
RIB_OFFSET = 5.0
CHAMFER_SIZE = 0.5
CORNER_FILLET_SIZE = 0.25

half_length = LEAF_LENGTH / 2
half_width = LEAF_WIDTH / 2
leaf = s3d.extrude("Leaf", s3d.poly([(-half_length + CHAMFER_SIZE, -half_width), (half_length - CHAMFER_SIZE, -half_width), (half_length, -half_width + CHAMFER_SIZE), (half_length, half_width - CHAMFER_SIZE), (half_length - CHAMFER_SIZE, half_width), (-half_length + CHAMFER_SIZE, half_width), (-half_length, half_width - CHAMFER_SIZE), (-half_length, -half_width + CHAMFER_SIZE)]), LEAF_THICKNESS)
rib = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT), x=LEAF_LENGTH / 4, y=LEAF_WIDTH / 2 - RIB_OFFSET)
s3d.join(leaf, rib)
outer_pocket = s3d.at(s3d.box("Outer pocket tool", POCKET_LENGTH, POCKET_OUTER_WIDTH, POCKET_STEP1_DEPTH + LEAF_THICKNESS), z=LEAF_THICKNESS - POCKET_STEP1_DEPTH)
s3d.cut(leaf, outer_pocket)
inner_pocket = s3d.at(s3d.box("Inner pocket tool", POCKET_LENGTH, POCKET_INNER_WIDTH, POCKET_STEP1_DEPTH + POCKET_STEP2_DEPTH + LEAF_THICKNESS), z=LEAF_THICKNESS - POCKET_STEP1_DEPTH - POCKET_STEP2_DEPTH)
s3d.cut(leaf, inner_pocket)
s3d.hole(leaf, PILOT_HOLE_DIAMETER)
s3d.hole(leaf, MOUNT_HOLE_DIAMETER, on=[(-LEAF_LENGTH / 2 + MOUNT_HOLE_OFFSET, 0), (LEAF_LENGTH / 2 - MOUNT_HOLE_OFFSET, 0)])
s3d.fillet(leaf, CORNER_FILLET_SIZE, edges="all")