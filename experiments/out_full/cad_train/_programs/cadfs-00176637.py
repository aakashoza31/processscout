import sand3d as s3d

PART_LENGTH = 60.0
PART_HEIGHT = 36.0
PART_DEPTH = 25.0
LETTER_RELIEF = 1.0
LETTER_WIDTH_FRACTION = 0.75
LETTER_SIZE = PART_HEIGHT / 4.5

base = s3d.box("Klaudyna_Block", PART_LENGTH, PART_HEIGHT, PART_DEPTH)
letter_profile = s3d.text("Klaudyna", LETTER_SIZE)
letters = s3d.extrude("Klaudyna_Text", letter_profile, LETTER_RELIEF * 1.5)
letters = s3d.scale(letters, PART_LENGTH * LETTER_WIDTH_FRACTION / (LETTER_SIZE * 4.7))
letters = s3d.transform(letters, x=0, y=0, z=PART_DEPTH - LETTER_RELIEF / 2 - 0.3)
s3d.join(base, letters)