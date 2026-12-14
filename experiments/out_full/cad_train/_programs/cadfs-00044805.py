import sand3d as s3d

OUTER_RADIUS = 12.0
BORE_RADIUS = 2.4
EXTRUSION_DEPTH = 150.0
SLOT_WIDTH = 2.0
SLOT_DEPTH = 1.6
SLOT_COUNT = 6
SEGMENT_COUNT = 96

part = s3d.cylinder("Part", 2 * OUTER_RADIUS, EXTRUSION_DEPTH)
s3d.hole(part, 2 * BORE_RADIUS)
slot_tool = s3d.box("slot cutter", SLOT_DEPTH + 2.0, SLOT_WIDTH, EXTRUSION_DEPTH + 2.0)
slot_radius = OUTER_RADIUS - SLOT_DEPTH / 2.0
slots = s3d.at(slot_tool, on=s3d.ring(SLOT_COUNT, slot_radius))
s3d.cut(part, slots)