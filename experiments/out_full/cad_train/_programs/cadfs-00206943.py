import sand3d as s3d

HALF_STRAIGHT = 26
END_RADIUS = 32
HALF_WIDTH = END_RADIUS
SLOT_RADIUS = 4
SLOT_INNER_OFFSET = 41
SLOT_OUTER_OFFSET = 49
THICKNESS = 8

plate = s3d.extrude("Plate", s3d.slot(2 * HALF_STRAIGHT + 2 * END_RADIUS, 2 * HALF_WIDTH), THICKNESS)
slot_center_offset = (SLOT_INNER_OFFSET + SLOT_OUTER_OFFSET) / 2
slot_cutter = s3d.extrude("Slot cutter", s3d.slot(4 * SLOT_RADIUS, 2 * SLOT_RADIUS), THICKNESS + 2)
slot_cutters = s3d.at(slot_cutter, on=s3d.grid(2, 1, 2 * slot_center_offset), z=-1)
s3d.cut(plate, slot_cutters)