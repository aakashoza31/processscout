import sand3d as s3d

OUTER_RADIUS = 14
CENTER_HOLE_RADIUS = 1.5
SLOT_HALF_WIDTH = 7
SLOT_INNER_Y = 7
SLOT_OUTER_Y = 10
EXTRUSION_DEPTH = 3
EXTRUSION_OFFSET = 25

part = s3d.cylinder("Part", 2 * OUTER_RADIUS, EXTRUSION_DEPTH)
s3d.hole(part, 2 * CENTER_HOLE_RADIUS)
slot_width = 2 * SLOT_HALF_WIDTH
slot_length = SLOT_OUTER_Y - SLOT_INNER_Y
slot_center_y = (SLOT_INNER_Y + SLOT_OUTER_Y) / 2
slot = s3d.box("slot", slot_width, slot_length, EXTRUSION_DEPTH + 2)
slot = s3d.at(slot, z=-1)
slots = s3d.at(slot, on=[s3d.Frame((0, slot_center_y, 0)), s3d.Frame((0, -slot_center_y, 0))])
s3d.cut(part, slots)