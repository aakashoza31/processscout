import sand3d as s3d

LEAF_LENGTH = 80
LEAF_WIDTH = 30
LEAF_THICKNESS = 5
RIB_HEIGHT = 20
RIB_THICKNESS = 2
RIB_OFFSET_FROM_CENTER = -20
PIN_HOLE_DIAMETER = 5
PIN_HOLE_MARGIN = 2
SLOT_WIDTH = 4
SLOT_LENGTH = 12
CHAMFER_DIST = 0.5

leaf = s3d.extrude("Leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH, chamfer=CHAMFER_DIST), LEAF_THICKNESS)
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_HEIGHT, RIB_THICKNESS, chamfer=CHAMFER_DIST), RIB_THICKNESS), x=RIB_OFFSET_FROM_CENTER, z=LEAF_THICKNESS)
s3d.join(leaf, rib)
slot_tool = s3d.at(s3d.extrude("Slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, chamfer=CHAMFER_DIST), LEAF_THICKNESS + CHAMFER_DIST), z=LEAF_THICKNESS + RIB_THICKNESS - LEAF_THICKNESS)
s3d.cut(leaf, s3d.at(slot_tool, on=s3d.grid(3, 1, LEAF_LENGTH / 3)))
pin_tool = s3d.at(s3d.cylinder("Pin tool", PIN_HOLE_DIAMETER, LEAF_LENGTH + 2 * CHAMFER_DIST), y=PIN_HOLE_MARGIN, z=LEAF_THICKNESS / 2, ry=90, anchor="center")
s3d.cut(leaf, pin_tool)