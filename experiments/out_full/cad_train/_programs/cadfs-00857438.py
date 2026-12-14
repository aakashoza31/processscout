import sand3d as s3d

PLATE_LENGTH = 75.0
PLATE_WIDTH = 20.0
PLATE_THICKNESS = 3.0
HOLE_X = 70.0
HOLE_DIAMETER = 5.0
TEXT_SIZE = 13.2
TEXT_HEIGHT = 2.0

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=(HOLE_X - PLATE_LENGTH / 2, 0))
text = s3d.extrude("Raised OSCAR", s3d.text("OSCAR", TEXT_SIZE), TEXT_HEIGHT)
text = s3d.at(text, z=PLATE_THICKNESS)
s3d.join(plate, text)