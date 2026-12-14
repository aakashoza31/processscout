import sand3d as s3d

PLATE_LENGTH = 100
PLATE_WIDTH = 50
PLATE_THICKNESS = 3
PLATE_OFFSET = 25
LETTER_HEIGHT = 12
LETTER_DEPTH = 3
LETTER_PENETRATION = 0.01
TEXT_STRING = "Eric"

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
letter_profile = s3d.text(TEXT_STRING, LETTER_HEIGHT)
letters = s3d.extrude("Eric", letter_profile, LETTER_DEPTH)
letters = s3d.at(letters, z=PLATE_THICKNESS - LETTER_PENETRATION)
s3d.join(plate, letters)