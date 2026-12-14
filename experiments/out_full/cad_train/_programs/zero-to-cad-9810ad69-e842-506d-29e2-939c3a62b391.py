import sand3d as s3d

LEAF_LENGTH = 80
LEAF_WIDTH = 30
LEAF_THICKNESS = 4
RIB_LENGTH = LEAF_LENGTH * 0.6
RIB_WIDTH = LEAF_WIDTH * 0.3
RIB_EXTRA_THICKNESS = 2
SET_SCREW_DIAMETER = 4
SET_SCREW_OFFSET_X = LEAF_LENGTH * 0.25
SET_SCREW_OFFSET_Y = LEAF_WIDTH * 0.15
CHAMFER_SIZE = 0.5
SLOT_LENGTH = LEAF_LENGTH * 0.9
SLOT_WIDTH = 2
SLOT_DEPTH = LEAF_THICKNESS * 0.8
SLOT_SPACING = 5
NUM_SLOTS = int((LEAF_WIDTH - 2 * SLOT_SPACING) // (SLOT_WIDTH + SLOT_SPACING))

leaf = s3d.extrude("Leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH, chamfer=CHAMFER_SIZE), LEAF_THICKNESS)
rib_center_y = -LEAF_WIDTH / 2 + (LEAF_WIDTH - RIB_WIDTH) / 2
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_LENGTH, RIB_WIDTH, chamfer=CHAMFER_SIZE), RIB_EXTRA_THICKNESS), y=rib_center_y, z=LEAF_THICKNESS)
s3d.join(leaf, rib)
hole_x = -LEAF_LENGTH / 2 + SET_SCREW_OFFSET_X
hole_y = rib_center_y - LEAF_WIDTH / 2 + SET_SCREW_OFFSET_Y
s3d.hole(leaf, SET_SCREW_DIAMETER, on=(hole_x, hole_y))
slot_x = -LEAF_LENGTH / 2 + SLOT_SPACING + SLOT_LENGTH / 2
slot_y = rib_center_y - LEAF_WIDTH / 2 + SLOT_SPACING + SLOT_WIDTH / 2 + (NUM_SLOTS - 1) * (SLOT_WIDTH + SLOT_SPACING) / 2
slot_frames = s3d.grid(1, NUM_SLOTS, 0, SLOT_WIDTH + SLOT_SPACING).move(x=slot_x, y=slot_y)
slot_tool = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), SLOT_DEPTH + LEAF_THICKNESS), z=LEAF_THICKNESS + RIB_EXTRA_THICKNESS - SLOT_DEPTH)
s3d.cut(leaf, s3d.at(slot_tool, on=slot_frames))