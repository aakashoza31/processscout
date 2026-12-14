import sand3d as s3d

OUTER_HALF_WIDTH = 100.0
OUTER_CORNER_RADIUS = 20.0
INNER_HALF_WIDTH = 90.0
INNER_CORNER_RADIUS = 10.0
TUBE_LENGTH = 500.0
TUBE_START = -25.0
SLOT_WIDTH = 14.0
SLOT_LENGTH = 150.0
SLOT_DEPTH = 30.0
SLOT_START = TUBE_START + TUBE_LENGTH - SLOT_LENGTH
PROFILE_SEGMENTS = 16

body = s3d.extrude("RoundedTube", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH, r=OUTER_CORNER_RADIUS), TUBE_LENGTH)
s3d.at(body, z=TUBE_START)
inner = s3d.extrude("InnerVoid", s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_WIDTH, r=INNER_CORNER_RADIUS), TUBE_LENGTH + 2)
s3d.at(inner, z=TUBE_START - 1.0)
s3d.cut(body, inner)
top_slot = s3d.box("TopSlot", SLOT_WIDTH, SLOT_DEPTH, SLOT_LENGTH)
s3d.at(top_slot, x=0, y=OUTER_HALF_WIDTH - SLOT_DEPTH / 2, z=SLOT_START)
s3d.cut(body, top_slot)
side_slot = s3d.box("SideSlot", SLOT_DEPTH, SLOT_WIDTH, SLOT_LENGTH)
s3d.at(side_slot, x=OUTER_HALF_WIDTH - SLOT_DEPTH / 2, y=0, z=SLOT_START)
s3d.cut(body, side_slot)