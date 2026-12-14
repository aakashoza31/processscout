import sand3d as s3d

OVERALL_WIDTH = 76.2
OVERALL_HEIGHT = 76.2
OVERALL_DEPTH = 76.2
SLOT_LEFT = -52.3
SLOT_RIGHT = -26.9
SLOT_DEPTH = 50.8

part = s3d.box("Part", OVERALL_WIDTH, OVERALL_HEIGHT, OVERALL_DEPTH)
slot_width = SLOT_RIGHT - SLOT_LEFT
slot_center_x = (SLOT_LEFT + SLOT_RIGHT) / 2 + OVERALL_WIDTH / 2
remaining_depth = OVERALL_DEPTH - SLOT_DEPTH
cutter = s3d.at(s3d.box("SlotCutter", slot_width, OVERALL_HEIGHT, SLOT_DEPTH), x=slot_center_x, z=remaining_depth)
s3d.cut(part, cutter)