import sand3d as s3d

PLATE_HALF_WIDTH = 40
PLATE_HALF_HEIGHT = 27.5
PLATE_THICKNESS = 3.175
SIDE_NOTCH_INNER_X = 36.825
SIDE_NOTCH_HALF_HEIGHT = 7.5
EDGE_SLOT_INNER_Y = 24.325
EDGE_SLOT_WIDTH = 15
EDGE_SLOT_PITCH = 35
CENTRAL_OPENING_OUTER_X = 36.825
CENTRAL_OPENING_INNER_X = 27.825
CENTRAL_NOTCH_HALF_HEIGHT = 1.55
CENTRAL_STEP_OUTER_X = 33.075
CENTRAL_STEP_INNER_X = 30.575
CENTRAL_STEP_HALF_HEIGHT = 2.65
CUT_MARGIN = PLATE_THICKNESS

side_notch_depth = PLATE_HALF_WIDTH - SIDE_NOTCH_INNER_X
edge_slot_depth = PLATE_HALF_HEIGHT - EDGE_SLOT_INNER_Y
central_notch_width = CENTRAL_OPENING_OUTER_X - CENTRAL_OPENING_INNER_X
central_step_width = CENTRAL_STEP_OUTER_X - CENTRAL_STEP_INNER_X
plate = s3d.extrude("Plate", s3d.rect(2 * PLATE_HALF_WIDTH, 2 * PLATE_HALF_HEIGHT), PLATE_THICKNESS)
cut_h = PLATE_THICKNESS + 2 * CUT_MARGIN
side = s3d.extrude("side cutters", s3d.rect(side_notch_depth + CUT_MARGIN, 2 * SIDE_NOTCH_HALF_HEIGHT), cut_h)
side = s3d.at(side, x=PLATE_HALF_WIDTH, z=-CUT_MARGIN)
side_l = s3d.at(s3d.copy(side), x=-PLATE_HALF_WIDTH)
slot_tool = s3d.extrude("edge slots", s3d.rect(EDGE_SLOT_WIDTH, edge_slot_depth + CUT_MARGIN), cut_h)
slots = s3d.at(slot_tool, on=s3d.grid(2, 1, EDGE_SLOT_PITCH).move(y=PLATE_HALF_HEIGHT), z=-CUT_MARGIN)
slot_tool_b = s3d.extrude("bottom edge slots", s3d.rect(EDGE_SLOT_WIDTH, edge_slot_depth + CUT_MARGIN), cut_h)
slots_b = s3d.at(slot_tool_b, on=s3d.grid(2, 1, EDGE_SLOT_PITCH).move(y=-PLATE_HALF_HEIGHT), z=-CUT_MARGIN)
central = s3d.extrude("central opening", s3d.rect(central_notch_width, 2 * CENTRAL_NOTCH_HALF_HEIGHT), cut_h)
central = s3d.at(central, x=-(CENTRAL_OPENING_OUTER_X + CENTRAL_OPENING_INNER_X) / 2, z=-CUT_MARGIN)
step = s3d.extrude("central step", s3d.rect(central_step_width, 2 * CENTRAL_STEP_HALF_HEIGHT), cut_h)
step = s3d.at(step, x=-(CENTRAL_STEP_INNER_X + CENTRAL_STEP_OUTER_X) / 2, z=-CUT_MARGIN)
s3d.cut(plate, side, side_l, slots, slots_b, central, step)
