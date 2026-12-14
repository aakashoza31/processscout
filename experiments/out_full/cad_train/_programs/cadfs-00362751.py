import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_HEIGHT = 3.0
LETTER_HEIGHT = 1.0
LETTER_SIZE = 12.0
TEXT_OVERLAP = 0.01

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_HEIGHT)
text = s3d.extrude("RaisedText", s3d.text("Semih", LETTER_SIZE), LETTER_HEIGHT + TEXT_OVERLAP)
text = s3d.at(text, z=PLATE_HEIGHT - TEXT_OVERLAP)
s3d.join(plate, text)