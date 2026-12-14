import sand3d as s3d

OUTER_RADIUS = 44.45
BORE_RADIUS = 8.89
SLOT_START_RADIUS = 9.52
SLOT_END_RADIUS = 43.81
SLOT_WIDTH = 0.635
THICKNESS = 12.7
EXTRUSION_OFFSET = 25.4
SLOT_COUNT = 8
BOOLEAN_MARGIN = 1.0

wheel = s3d.cylinder("Wheel", OUTER_RADIUS * 2, THICKNESS)
s3d.hole(wheel, BORE_RADIUS * 2)
slot_length = SLOT_END_RADIUS - SLOT_START_RADIUS
slot_center_radius = (SLOT_START_RADIUS + SLOT_END_RADIUS) / 2
slot_tool = s3d.box("Radial slot", slot_length, SLOT_WIDTH, THICKNESS + 2 * BOOLEAN_MARGIN)
slot_tool = s3d.at(slot_tool, z=-BOOLEAN_MARGIN)
slot_tool = s3d.at(slot_tool, on=s3d.ring(SLOT_COUNT, slot_center_radius))
s3d.cut(wheel, slot_tool)