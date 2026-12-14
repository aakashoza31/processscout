import sand3d as s3d

OUTER_DIAMETER = 68.0
PLATE_THICKNESS = 3.0
CENTER_HOLE_DIAMETER = 3.0
GROOVE_WIDTH = 1.0
GROOVE_DEPTH = 0.6
GROOVE_INNER_RADIUS = 2.5
GROOVE_OUTER_RADIUS = 34.0
LETTER_SIZE = 8.0
LETTER_DEPTH = 2.0
LETTER_X = 10.0
LETTER_Y = 8.0

groove_length = GROOVE_OUTER_RADIUS - GROOVE_INNER_RADIUS
groove_center = (GROOVE_OUTER_RADIUS + GROOVE_INNER_RADIUS) / 2
plate = s3d.cylinder("Plate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.hole(plate, CENTER_HOLE_DIAMETER)
grooves = s3d.at(s3d.box("Radial groove", groove_length, GROOVE_WIDTH, GROOVE_DEPTH), on=s3d.ring(4, groove_center).move(z=PLATE_THICKNESS - GROOVE_DEPTH))
s3d.cut(plate, grooves)
letters = s3d.extrude("68", s3d.text("68", LETTER_SIZE), LETTER_DEPTH)
letters = s3d.at(letters, x=LETTER_X, y=LETTER_Y, z=PLATE_THICKNESS)
s3d.join(plate, letters)