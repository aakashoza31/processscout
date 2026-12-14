import sand3d as s3d

BORE_RADIUS = 4.0
HUB_RADIUS = 10.0
FLANGE_RADIUS = 20.0
HUB_DEPTH = 5.5
FLANGE_DEPTH = 1.5
SLOT_WIDTH = 2.0
SLOT_INNER_Y = 12.0
SLOT_OUTER_Y = 22.0

part = s3d.cylinder("Part", HUB_RADIUS * 2, HUB_DEPTH)
flange = s3d.at(s3d.cylinder("Flange", FLANGE_RADIUS * 2, FLANGE_DEPTH), z=HUB_DEPTH)
s3d.join(part, flange)
s3d.hole(part, BORE_RADIUS * 2)
slot_length = SLOT_OUTER_Y - SLOT_INNER_Y
slot = s3d.at(s3d.box("Slot", SLOT_WIDTH, slot_length, HUB_DEPTH + FLANGE_DEPTH + 2.0), y=(SLOT_INNER_Y + SLOT_OUTER_Y) / 2, z=-1.0)
s3d.cut(part, slot)