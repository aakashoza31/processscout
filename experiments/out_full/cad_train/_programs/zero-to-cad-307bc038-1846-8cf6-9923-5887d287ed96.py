import sand3d as s3d
OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
PAD_DIAMETER = 30.0
PAD_HEIGHT = 8.0
HOLE_DIAMETER = 6.0
TOP_POCKET_DEPTH = 2.0
plate = s3d.cylinder("plate", OUTER_DIAMETER, PLATE_THICKNESS)
pad = s3d.at(s3d.cylinder("pad", PAD_DIAMETER, PAD_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, pad)
s3d.hole(plate, HOLE_DIAMETER, depth=PLATE_THICKNESS + PAD_HEIGHT - TOP_POCKET_DEPTH, on=plate.face("bottom"))