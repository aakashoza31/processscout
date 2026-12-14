import sand3d as s3d

DISK_DIAMETER = 25.4
DISK_THICKNESS = 2
LETTER_HEIGHT = 8
LETTER_DEPTH = 2
TEXT_X = -5.73
TEXT_Y = -4

base = s3d.cylinder("Base", DISK_DIAMETER, DISK_THICKNESS)
letters = s3d.extrude("Raised lettering", s3d.text("R1", LETTER_HEIGHT), LETTER_DEPTH)
letters = s3d.at(letters, x=TEXT_X, y=TEXT_Y, z=DISK_THICKNESS)
s3d.join(base, letters)