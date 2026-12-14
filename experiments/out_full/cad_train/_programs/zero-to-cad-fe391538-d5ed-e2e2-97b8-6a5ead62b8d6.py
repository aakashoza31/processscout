import sand3d as s3d

LEAF_LENGTH = 80
LEAF_WIDTH = 30
LEAF_THICKNESS = 8
KNUCKLE_RADIUS = 12
PIVOT_BORE_DIA = 6
SLOT_LENGTH = 20
SLOT_WIDTH = 6
MARGIN = 4
SLOT_CENTER_OFFSET = LEAF_WIDTH / 2 - SLOT_WIDTH / 2 - MARGIN

leaf = s3d.box("leaf", LEAF_LENGTH, LEAF_WIDTH, LEAF_THICKNESS)
knuckle = s3d.at(s3d.cylinder("knuckle", 2 * KNUCKLE_RADIUS, LEAF_THICKNESS), x=LEAF_LENGTH / 2 - KNUCKLE_RADIUS)
s3d.join(leaf, knuckle)
s3d.hole(leaf, PIVOT_BORE_DIA, on=(LEAF_LENGTH / 2 - KNUCKLE_RADIUS, 0))
s3d.hole(leaf, SLOT_WIDTH, on=s3d.grid(1, 2, 0, 2 * SLOT_CENTER_OFFSET).move(x=-LEAF_LENGTH / 4), depth=None)
# Replace round slots with the source's square-ended rectangular through-slots.
s3d.cut(leaf, s3d.at(s3d.extrude("slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), LEAF_THICKNESS + 2 * (LEAF_THICKNESS / 2)), x=-LEAF_LENGTH / 4, y=SLOT_CENTER_OFFSET, z=-LEAF_THICKNESS / 2))
s3d.cut(leaf, s3d.at(s3d.extrude("slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), LEAF_THICKNESS + 2 * (LEAF_THICKNESS / 2)), x=-LEAF_LENGTH / 4, y=-SLOT_CENTER_OFFSET, z=-LEAF_THICKNESS / 2))