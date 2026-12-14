import sand3d as s3d

PLATE_LENGTH = 75.0
PLATE_HEIGHT = 20.0
PLATE_DEPTH = 3.0
HOLE_RADIUS = 2.5
HOLE_X = 64.17
HOLE_Y = -10.97
EMBOSS_DEPTH = 2.0
TEXT_SIZE = 5.0
TEXT_OVERLAP = 0.01

plate = s3d.box("Eric_plate", PLATE_LENGTH, PLATE_HEIGHT, PLATE_DEPTH)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(HOLE_X - PLATE_LENGTH / 2, HOLE_Y + PLATE_HEIGHT / 2))
text = s3d.extrude("Eric", s3d.text("Eric", TEXT_SIZE), EMBOSS_DEPTH)
text = s3d.at(text, x=0, y=0, z=PLATE_DEPTH - TEXT_OVERLAP)
s3d.join(plate, text)