import sand3d as s3d

PLATE_WIDTH = 400
PLATE_HEIGHT = 240
PLATE_THICKNESS = 6
EDGE_NOTCH_DEPTH = 6
EDGE_NOTCH_WIDTH = 20
SIDE_NOTCH_DEPTH = 6
SIDE_NOTCH_HEIGHT = 20
TOP_NOTCH_COUNT = 8
SIDE_NOTCH_COUNT = 5
TOP_NOTCH_SPACING = 40
SIDE_NOTCH_SPACING = 40

plate = s3d.extrude("notched_plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
edge_tool = s3d.extrude("edge_notch_tool", s3d.rect(EDGE_NOTCH_WIDTH, EDGE_NOTCH_DEPTH), PLATE_THICKNESS)
top_cuts = s3d.at(s3d.copy(edge_tool), on=s3d.grid(TOP_NOTCH_COUNT, 1, TOP_NOTCH_SPACING).move(x=-20, y=PLATE_HEIGHT / 2 - EDGE_NOTCH_DEPTH / 2))
bottom_cuts = s3d.at(s3d.copy(edge_tool), on=s3d.grid(TOP_NOTCH_COUNT, 1, TOP_NOTCH_SPACING).move(x=-20, y=-PLATE_HEIGHT / 2 + EDGE_NOTCH_DEPTH / 2))
side_tool = s3d.extrude("side_notch_tool", s3d.rect(SIDE_NOTCH_DEPTH, SIDE_NOTCH_HEIGHT), PLATE_THICKNESS)
right_cuts = s3d.at(s3d.copy(side_tool), on=s3d.grid(1, SIDE_NOTCH_COUNT, 0, SIDE_NOTCH_SPACING).move(x=PLATE_WIDTH / 2 - SIDE_NOTCH_DEPTH / 2))
left_cuts = s3d.at(s3d.copy(side_tool), on=s3d.grid(1, SIDE_NOTCH_COUNT, 0, SIDE_NOTCH_SPACING).move(x=-PLATE_WIDTH / 2 + SIDE_NOTCH_DEPTH / 2))
s3d.cut(plate, top_cuts, bottom_cuts, right_cuts, left_cuts)
s3d.delete(edge_tool)
s3d.delete(side_tool)