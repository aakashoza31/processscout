import sand3d as s3d

HALF_WIDTH = 66.675
TOP_Y = 69.85
BOTTOM_Y = -69.85
PLATE_THICKNESS = 6.35
NOTCH_TOP_Y = 59.69
NOTCH_BOTTOM_Y = -63.5
FIRST_LINE_X = -60.325
LINE_SPACING = 18.14
NOTCH_WIDTH = LINE_SPACING
NOTCH_PITCH = 2 * LINE_SPACING
NOTCH_COUNT = 4
CUT_DEPTH = 25.4

plate = s3d.box("Plate", 2 * HALF_WIDTH, TOP_Y - BOTTOM_Y, PLATE_THICKNESS)
s3d.at(plate, y=(TOP_Y + BOTTOM_Y) / 2)
notches = s3d.box("Notch tool", NOTCH_WIDTH, TOP_Y - NOTCH_TOP_Y, CUT_DEPTH)
s3d.at(notches, y=(TOP_Y + NOTCH_TOP_Y) / 2, z=(PLATE_THICKNESS - CUT_DEPTH) / 2)
notch_frames = s3d.grid(NOTCH_COUNT, 1, NOTCH_PITCH).move(x=FIRST_LINE_X + LINE_SPACING / 2 + 1.5 * NOTCH_PITCH)
top_tools = s3d.at(notches, on=notch_frames)
bottom = s3d.box("Notch tool", NOTCH_WIDTH, NOTCH_BOTTOM_Y - BOTTOM_Y, CUT_DEPTH)
s3d.at(bottom, y=(BOTTOM_Y + NOTCH_BOTTOM_Y) / 2, z=(PLATE_THICKNESS - CUT_DEPTH) / 2)
bottom_tools = s3d.at(bottom, on=notch_frames)
s3d.cut(plate, top_tools, bottom_tools)