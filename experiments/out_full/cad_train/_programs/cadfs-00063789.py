import sand3d as s3d

HALF_WIDTH = 609.6
BOTTOM_Y = -523.78
TOP_Y = 1911.45
PLATE_LENGTH = TOP_Y - BOTTOM_Y
PLATE_THICKNESS = 9.525
EDGE_RECESS_DEPTH = 6.35
EDGE_RECESS_LENGTH = PLATE_THICKNESS / 2
THROUGH_DEPTH = 25.4
SLOT_WIDTH = 1.5875
SLOT_LENGTH = 1.5875
SLOT_CENTERS = 6
SLOT_SPACING = 152.4
SLOT_Y_MIN = 3.175
SLOT_Y_MAX = 4.7625
SIDE_CUT_START = 0.0
SIDE_CUT_END = 454.025
SIDE_CUT_LENGTH = SIDE_CUT_END - SIDE_CUT_START
SIDE_CUT_DEPTH = 25.4

plate = s3d.box("Plate", 2 * HALF_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
s3d.at(plate, y=(BOTTOM_Y + TOP_Y) / 2)
recess_tool = s3d.box("Edge recess tool", EDGE_RECESS_DEPTH, EDGE_RECESS_LENGTH, THROUGH_DEPTH)
recess_tool = s3d.at(recess_tool, y=-EDGE_RECESS_LENGTH / 2)
s3d.cut(plate, s3d.at(s3d.copy(recess_tool), x=-(HALF_WIDTH - EDGE_RECESS_DEPTH / 2)), s3d.at(recess_tool, x=HALF_WIDTH - EDGE_RECESS_DEPTH / 2))
slot_tool = s3d.box("Slot tool", SLOT_WIDTH, SLOT_LENGTH, THROUGH_DEPTH)
slot_tool = s3d.at(slot_tool, y=(SLOT_Y_MIN + SLOT_Y_MAX) / 2)
s3d.cut(plate, s3d.at(slot_tool, on=s3d.grid(SLOT_CENTERS, 1, SLOT_SPACING)))
side_tool = s3d.box("Side recess tool", SIDE_CUT_DEPTH, SIDE_CUT_LENGTH, THROUGH_DEPTH)
side_tool = s3d.at(side_tool, x=-HALF_WIDTH + SIDE_CUT_DEPTH / 2, y=(SIDE_CUT_START + SIDE_CUT_END) / 2)
s3d.cut(plate, side_tool)