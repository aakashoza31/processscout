import sand3d as s3d
PLATE_WIDTH = 366
PLATE_LENGTH = 525
PLATE_THICKNESS = 12
CUT_WIDTH = 6
CUT_HEIGHT = 6
CUT_DEPTH = 25
plate = s3d.box("Plate", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
front_opening = s3d.at(s3d.box("Front opening", CUT_WIDTH, PLATE_LENGTH, CUT_HEIGHT), x=-PLATE_WIDTH / 2 + 2 * CUT_WIDTH, z=PLATE_THICKNESS - CUT_HEIGHT)
end_cut_a = s3d.at(s3d.box("Lower end cut A", CUT_DEPTH, CUT_WIDTH, CUT_HEIGHT), x=PLATE_WIDTH / 2 - CUT_DEPTH / 2, y=-PLATE_LENGTH / 2 + CUT_WIDTH / 2, z=0)
end_cut_b = s3d.at(s3d.box("Lower end cut B", CUT_DEPTH, CUT_WIDTH, CUT_HEIGHT), x=PLATE_WIDTH / 2 - CUT_DEPTH / 2, y=PLATE_LENGTH / 2 - CUT_WIDTH / 2, z=0)
s3d.cut(plate, front_opening, end_cut_a, end_cut_b)