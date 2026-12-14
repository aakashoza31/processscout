import sand3d as s3d
OUTER_WIDTH = 123.0
OUTER_DEPTH = 123.0
CORNER_RADIUS = 2.0
PLATE_THICKNESS = 10.0
NOTCH_WIDTH = 2.2
NOTCH_DEPTH = 2.2
NOTCH_OFFSET = 34.0
plate = s3d.extrude("rounded_plate", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, r=CORNER_RADIUS), PLATE_THICKNESS)
notches = s3d.box("notch_tool", NOTCH_WIDTH, NOTCH_DEPTH, PLATE_THICKNESS + 2.0)
notches = s3d.at(notches, on=s3d.grid(2, 1, 2 * NOTCH_OFFSET).move(y=OUTER_DEPTH / 2.0))
s3d.cut(plate, notches)
notches = s3d.box("notch_tool", NOTCH_WIDTH, NOTCH_DEPTH, PLATE_THICKNESS + 2.0)
notches = s3d.at(notches, on=s3d.grid(2, 1, 2 * NOTCH_OFFSET).move(y=-OUTER_DEPTH / 2.0))
s3d.cut(plate, notches)
notches = s3d.box("notch_tool", NOTCH_WIDTH, NOTCH_DEPTH, PLATE_THICKNESS + 2.0)
notches = s3d.at(notches, on=s3d.grid(1, 2, 0, 2 * NOTCH_OFFSET).move(x=OUTER_WIDTH / 2.0))
s3d.cut(plate, notches)
notches = s3d.box("notch_tool", NOTCH_WIDTH, NOTCH_DEPTH, PLATE_THICKNESS + 2.0)
notches = s3d.at(notches, on=s3d.grid(1, 2, 0, 2 * NOTCH_OFFSET).move(x=-OUTER_WIDTH / 2.0))
s3d.cut(plate, notches)