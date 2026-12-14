import sand3d as s3d

OUTER_RADIUS = 10.0
BORE_RADIUS = 7.75
BORE_OFFSET_X = 0.138
PART_HEIGHT = 5.0
BORE_DEPTH = 25.4
SLOT_END_X = -8.96
SLOT_HALF_WIDTH = 2.5
SLOT_DEPTH = 80.0
SEGMENTS = 128

part = s3d.cylinder("Part", 2 * OUTER_RADIUS, PART_HEIGHT)
s3d.hole(part, 2 * BORE_RADIUS, on=(BORE_OFFSET_X, 0), depth=BORE_DEPTH)
slot_length = -SLOT_END_X
slot = s3d.box("slot", slot_length, 2 * SLOT_HALF_WIDTH, SLOT_DEPTH)
slot = s3d.at(slot, x=SLOT_END_X / 2, z=PART_HEIGHT / 2 - SLOT_DEPTH / 2)
s3d.cut(part, slot)