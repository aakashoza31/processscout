import sand3d as s3d

PLATE_WIDTH = 133.45
PLATE_HEIGHT = 129.0
PLATE_THICKNESS = 25
SIDE_CUT_DEPTH = 5
SIDE_GROOVE_BOTTOM = 3.01
SIDE_GROOVE_TOP = 22.16
BACK_GROOVE_BOTTOM = 2.61
BACK_GROOVE_TOP = 20.26
TEXT_DEPTH = 7
TEXT_SIZE = 19
FRONT_TOOL_WIDTH = 129.53
FRONT_TOOL_X = -1.96
BACK_TOOL_WIDTH = 125.26
BACK_TOOL_X = 10.73
SIDE_TOOL_Y = 62.879

plate = s3d.box("SABIC plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
# Side-band tools extend one millimetre past the outside edge to avoid a residual skin.
front_groove = s3d.at(s3d.box("Front side groove tool", FRONT_TOOL_WIDTH, SIDE_CUT_DEPTH + 1, SIDE_GROOVE_TOP - SIDE_GROOVE_BOTTOM), x=FRONT_TOOL_X, y=SIDE_TOOL_Y, z=SIDE_GROOVE_BOTTOM)
s3d.cut(plate, front_groove)
back_groove = s3d.at(s3d.box("Back side groove tool", BACK_TOOL_WIDTH, SIDE_CUT_DEPTH + 1, BACK_GROOVE_TOP - BACK_GROOVE_BOTTOM), x=BACK_TOOL_X, y=-SIDE_TOOL_Y, z=BACK_GROOVE_BOTTOM)
s3d.cut(plate, back_groove)
engraving = s3d.at(s3d.extrude("SABIC text cutter", s3d.text("SABIC", TEXT_SIZE), TEXT_DEPTH), z=PLATE_THICKNESS-TEXT_DEPTH)
s3d.cut(plate, engraving)