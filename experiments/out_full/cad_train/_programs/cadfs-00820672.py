import sand3d as s3d

PLATE_HALF_X = 59.0
PLATE_HALF_Y = 57.5
PLATE_THICKNESS = 10.0
HOLE_RADIUS = 3.0
HOLE_X = 54.0
POCKET_LEFT = -49.0
POCKET_RIGHT = -2.0
POCKET_HALF_Y = 48.0
POCKET_DEPTH = 7.0
CORNER_CUT_INNER_X = 51.5
CORNER_CUT_INNER_Y = 50.0

plate = s3d.box("Plate", 2 * PLATE_HALF_X, 2 * PLATE_HALF_Y, PLATE_THICKNESS)
pocket = s3d.at(s3d.box("Pocket cutter", POCKET_RIGHT - POCKET_LEFT, 2 * POCKET_HALF_Y, POCKET_DEPTH), x=(POCKET_LEFT + POCKET_RIGHT) / 2)
s3d.cut(plate, pocket)
notch = s3d.at(s3d.box("Corner cutter", PLATE_HALF_X - CORNER_CUT_INNER_X, PLATE_HALF_Y - CORNER_CUT_INNER_Y, PLATE_THICKNESS + 2), x=(PLATE_HALF_X + CORNER_CUT_INNER_X) / 2, y=(PLATE_HALF_Y + CORNER_CUT_INNER_Y) / 2, z=PLATE_THICKNESS / 2)
other_notch = s3d.transform(s3d.copy(notch), mirror="y")
s3d.cut(plate, notch, other_notch)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(-HOLE_X, 0), (HOLE_X, 0)])