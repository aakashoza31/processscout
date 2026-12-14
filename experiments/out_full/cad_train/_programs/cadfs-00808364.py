import sand3d as s3d

PLATE_WIDTH = 45.0
PLATE_BOTTOM = 2.76
PLATE_TOP = 26.44
PLATE_HEIGHT = PLATE_TOP - PLATE_BOTTOM
PLATE_THICKNESS = 2.0
LETTER_DEPTH = 1.0
TARGET_THICKNESS = 3.005

plate = s3d.at(s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS), z=(TARGET_THICKNESS - PLATE_THICKNESS) / 2)
volvo = s3d.at(s3d.extrude("Volvo", s3d.text("Volvo", 7.0), LETTER_DEPTH), y=21.2 - (PLATE_BOTTOM + PLATE_TOP) / 2, z=TARGET_THICKNESS - LETTER_DEPTH)
experten = s3d.at(s3d.extrude("Experten", s3d.text("Experten", 6.5), LETTER_DEPTH), y=11.6 - (PLATE_BOTTOM + PLATE_TOP) / 2, z=TARGET_THICKNESS - LETTER_DEPTH)
stockholm = s3d.at(s3d.extrude("Stockholm", s3d.text("Stockholm", 5.8), LETTER_DEPTH), y=3.2 - (PLATE_BOTTOM + PLATE_TOP) / 2, z=TARGET_THICKNESS - LETTER_DEPTH)
s3d.join(plate, volvo, experten, stockholm)