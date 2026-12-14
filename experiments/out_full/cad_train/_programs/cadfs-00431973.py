import sand3d as s3d

HALF_WIDTH = 388.5
HALF_HEIGHT = 341
PLATE_THICKNESS = 12
PLATE_OFFSET = 25
CUT_DEPTH = 6
WINDOW_LEFT = -328.5
WINDOW_RIGHT = 308.5
WINDOW_BOTTOM = 121
WINDOW_TOP = 291
EDGE_INSET = 6
SLOT_BOTTOM = 105
SLOT_TOP = 111

plate = s3d.box("Plate", 2 * HALF_WIDTH, 2 * HALF_HEIGHT, PLATE_THICKNESS)
window = s3d.at(s3d.extrude("Window cutter", s3d.rect(WINDOW_RIGHT - WINDOW_LEFT, WINDOW_TOP - WINDOW_BOTTOM), PLATE_THICKNESS + 2), x=(WINDOW_LEFT + WINDOW_RIGHT) / 2, y=(WINDOW_BOTTOM + WINDOW_TOP) / 2, z=-1)
s3d.cut(plate, window)
groove = s3d.at(s3d.extrude("Horizontal groove cutter", s3d.rect(2 * HALF_WIDTH, SLOT_TOP - SLOT_BOTTOM), CUT_DEPTH), y=(SLOT_BOTTOM + SLOT_TOP) / 2)
top_rebate = s3d.at(s3d.extrude("Top edge rebate cutter", s3d.rect(2 * HALF_WIDTH, EDGE_INSET), CUT_DEPTH), y=HALF_HEIGHT - EDGE_INSET / 2)
left_rebate = s3d.at(s3d.extrude("Left edge rebate cutter", s3d.rect(EDGE_INSET, 2 * (HALF_HEIGHT - EDGE_INSET)), CUT_DEPTH), x=-HALF_WIDTH + EDGE_INSET / 2)
right_rebate = s3d.at(s3d.extrude("Right edge rebate cutter", s3d.rect(EDGE_INSET, 2 * (HALF_HEIGHT - EDGE_INSET)), CUT_DEPTH), x=HALF_WIDTH - EDGE_INSET / 2)
bottom_rebate = s3d.at(s3d.extrude("Bottom edge rebate cutter", s3d.rect(2 * (HALF_WIDTH - EDGE_INSET), EDGE_INSET), CUT_DEPTH), y=-HALF_HEIGHT + EDGE_INSET / 2)
s3d.cut(plate, groove, top_rebate, left_rebate, right_rebate, bottom_rebate)