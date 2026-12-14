import sand3d as s3d
PLATE_LENGTH = 75.0
PLATE_HEIGHT = 20.0
PLATE_THICKNESS = 3.0
HOLE_RADIUS = 2.5
HOLE_X = 70.0
LETTER_SIZE = 9.0
LETTER_DEPTH = 2.0
plate = s3d.box("Plate", PLATE_LENGTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=(HOLE_X - PLATE_LENGTH / 2, 0))
letters = s3d.extrude("BRIANA", s3d.text("BRIANA", LETTER_SIZE), LETTER_DEPTH)
letters = s3d.at(letters, x=0, y=0, z=PLATE_THICKNESS)
s3d.join(plate, letters)