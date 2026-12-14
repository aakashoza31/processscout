import sand3d as s3d

LEAF_LENGTH = 80
LEAF_WIDTH = 40
FINAL_THICKNESS = 3
RIB_WIDTH = 10
RIB_HEIGHT = 4
SLOT_WIDTH = 3
SLOT_LENGTH = 20
SLOT_SPACING = 12
CORNER_RADIUS = 2
CHAMFER_SIZE = 0.5

leaf = s3d.extrude("Leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH, r=CORNER_RADIUS), FINAL_THICKNESS)
rib = s3d.at(s3d.extrude("Rib", s3d.rect(LEAF_LENGTH, RIB_WIDTH, chamfer=CHAMFER_SIZE), RIB_HEIGHT), z=FINAL_THICKNESS)
s3d.join(leaf, rib)
slots = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, chamfer=CHAMFER_SIZE), FINAL_THICKNESS + RIB_HEIGHT + 1)
slots = s3d.at(slots, z=-(FINAL_THICKNESS + RIB_HEIGHT))
s3d.cut(leaf, s3d.at(slots, x=-LEAF_LENGTH / 4, y=-RIB_WIDTH / 2 - SLOT_SPACING), s3d.at(s3d.copy(slots), x=-LEAF_LENGTH / 4, y=RIB_WIDTH / 2 + SLOT_SPACING), s3d.at(s3d.copy(slots), x=LEAF_LENGTH / 4, y=-RIB_WIDTH / 2 - SLOT_SPACING), s3d.at(s3d.copy(slots), x=LEAF_LENGTH / 4, y=RIB_WIDTH / 2 + SLOT_SPACING))