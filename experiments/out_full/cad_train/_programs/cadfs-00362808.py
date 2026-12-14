import sand3d as s3d

HALF_EXTENT = 1524
CORNER_START = 635
PLATE_THICKNESS = 25.4
OPENING_HALF_WIDTH = 635
NOTCH_DEPTH = 76.2
NOTCH_WIDTH = 127
NOTCH_SPACING = 381
EDGE_OFFSET = 508
CORNER_DIAGONAL_OFFSET = 89.8
RELIEF_WIDTH = 76.2
RELIEF_HEIGHT = 127
RELIEF_DEPTH = 76.2

plate = s3d.extrude("Plate", s3d.poly([(-CORNER_START, HALF_EXTENT), (CORNER_START, HALF_EXTENT), (HALF_EXTENT, CORNER_START), (HALF_EXTENT, -CORNER_START), (CORNER_START, -HALF_EXTENT), (-CORNER_START, -HALF_EXTENT), (-HALF_EXTENT, -CORNER_START), (-HALF_EXTENT, CORNER_START)]), PLATE_THICKNESS)
s3d.hole(plate, 2 * OPENING_HALF_WIDTH)
side_tool = s3d.at(s3d.extrude("side notch", s3d.rect(NOTCH_DEPTH, NOTCH_WIDTH), 3 * PLATE_THICKNESS, both=True), z=PLATE_THICKNESS / 2)
side_frames = s3d.grid(2, 2, 0, 2 * EDGE_OFFSET).move(x=HALF_EXTENT - NOTCH_DEPTH / 2)
side_cut = s3d.at(s3d.copy(side_tool), on=side_frames)
left_cut = s3d.at(side_tool, on=side_frames.move(x=-2 * (HALF_EXTENT - NOTCH_DEPTH / 2)))
s3d.cut(plate, side_cut, left_cut)
s3d.delete(side_tool)
top_tool = s3d.at(s3d.extrude("top notch", s3d.rect(NOTCH_WIDTH, NOTCH_DEPTH), 3 * PLATE_THICKNESS, both=True), z=PLATE_THICKNESS / 2)
top_frames = s3d.grid(2, 2, 2 * EDGE_OFFSET, 0).move(y=HALF_EXTENT - NOTCH_DEPTH / 2)
top_cut = s3d.at(s3d.copy(top_tool), on=top_frames)
bottom_cut = s3d.at(top_tool, on=top_frames.move(y=-2 * (HALF_EXTENT - NOTCH_DEPTH / 2)))
s3d.cut(plate, top_cut, bottom_cut)
s3d.delete(top_tool)
s3d.at(plate, z=0)