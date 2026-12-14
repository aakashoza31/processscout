import sand3d as s3d
SIDE = 25.4
LENGTH = 127.0
CORNER_RADIUS = 3.81
CENTRAL_HOLE_RADIUS = 3.36
SLOT_WIDTH = 3.0988
SLOT_DEPTH = 6.35
CORNER_CHANNEL_RADIUS = 1.5494
CORNER_CHANNEL_OFFSET = 6.35

part = s3d.extrude("Extrusion", s3d.rect(SIDE, SIDE, r=CORNER_RADIUS), LENGTH)
s3d.hole(part, 2 * CENTRAL_HOLE_RADIUS)
slot_center = SIDE / 2 - SLOT_DEPTH / 2
slot_tool = s3d.extrude("slot tool", s3d.rect(SLOT_DEPTH + SLOT_WIDTH / 2, SLOT_WIDTH), LENGTH + 2)
slot_tools = s3d.at(slot_tool, x=slot_center, z=-1, on=s3d.ring(4, 0))
s3d.cut(part, slot_tools)
s3d.hole(part, SLOT_WIDTH, on=s3d.ring(4, SIDE / 2 - SLOT_DEPTH))
s3d.hole(part, 2 * CORNER_CHANNEL_RADIUS, on=s3d.ring(4, CORNER_CHANNEL_OFFSET * 2**0.5 / 2, start=45))