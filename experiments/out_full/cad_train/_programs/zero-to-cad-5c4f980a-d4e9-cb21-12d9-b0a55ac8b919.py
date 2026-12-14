import sand3d as s3d
LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 5.0
SLOT_LENGTH = 10.0
SLOT_WIDTH = 4.0
NUM_SLOTS = 4
SLOT_SPACING = 12.0
PIVOT_HOLE_DIAMETER = 6.0
PIVOT_OFFSET_X = 15.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_OFFSET = 8.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
RIB_DEPTH = 2.0
EDGE_CHAMFER = 0.8
leaf = s3d.extrude("Leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH), LEAF_THICKNESS)
s3d.pocket(leaf, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=LEAF_THICKNESS, on=s3d.grid(NUM_SLOTS, 1, SLOT_SPACING).move(x=-SLOT_SPACING * 1.5))
s3d.hole(leaf, PIVOT_HOLE_DIAMETER, on=(PIVOT_OFFSET_X, 0))
first_mount_x = PIVOT_OFFSET_X - LEAF_LENGTH / 2 + MOUNT_HOLE_OFFSET
first_mount_y = LEAF_WIDTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(leaf, MOUNT_HOLE_DIAMETER, on=[(first_mount_x, first_mount_y), (first_mount_x + LEAF_LENGTH - 2 * MOUNT_HOLE_OFFSET, first_mount_y)])
s3d.pocket(leaf, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=RIB_DEPTH, on=[s3d.Frame((LEAF_LENGTH / 4, LEAF_WIDTH / 4, 0), normal=(0, 0, -1)), s3d.Frame((LEAF_LENGTH / 4, -LEAF_WIDTH / 4, 0), normal=(0, 0, -1))])
s3d.chamfer(leaf, EDGE_CHAMFER, edges="side", angle=89.9)