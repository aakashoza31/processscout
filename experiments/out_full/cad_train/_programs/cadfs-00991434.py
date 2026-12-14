import sand3d as s3d

PLATE_WIDTH = 130.0
PLATE_HEIGHT = 70.0
PLATE_THICKNESS = 3.0
PLATE_Z = 25.0
NOTCH_DEPTH = 3.0
SIDE_NOTCH_HEIGHT = 10.0
BOTTOM_TOP_NOTCH_WIDTH = 10.0
BOTTOM_TOP_NOTCH_HEIGHT = 3.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
side_tools = s3d.at(s3d.box("side notch", NOTCH_DEPTH + 2.0, SIDE_NOTCH_HEIGHT, PLATE_THICKNESS + 2.0), on=s3d.grid(1, 3, 0, 20).move(x=-PLATE_WIDTH / 2 + NOTCH_DEPTH / 2))
side_tools_right = s3d.at(s3d.box("side notch right", NOTCH_DEPTH + 2.0, SIDE_NOTCH_HEIGHT, PLATE_THICKNESS + 2.0), on=s3d.grid(1, 3, 0, 20).move(x=PLATE_WIDTH / 2 - NOTCH_DEPTH / 2))
bottom_tools = s3d.at(s3d.box("edge notch", BOTTOM_TOP_NOTCH_WIDTH, BOTTOM_TOP_NOTCH_HEIGHT + 2.0, PLATE_THICKNESS + 2.0), on=s3d.grid(6, 1, 20, 0).move(y=-PLATE_HEIGHT / 2 + BOTTOM_TOP_NOTCH_HEIGHT / 2))
top_tools = s3d.at(s3d.box("edge notch top", BOTTOM_TOP_NOTCH_WIDTH, BOTTOM_TOP_NOTCH_HEIGHT + 2.0, PLATE_THICKNESS + 2.0), on=s3d.grid(6, 1, 20, 0).move(y=PLATE_HEIGHT / 2 - BOTTOM_TOP_NOTCH_HEIGHT / 2))
s3d.cut(plate, side_tools, side_tools_right, bottom_tools, top_tools)