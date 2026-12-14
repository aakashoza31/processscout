import sand3d as s3d

BASE_OFFSET = 25.4
BASE_DEPTH = 12.7
LETTER_HEIGHT = 2.54
LETTER_SIZE = 11.43
VOXEL_SIZE = 0.12

# Rounded measured vertices of the base's six-sided outline, in millimetres.
OUTLINE = [(6.24, 11.06), (12.70, 0.13), (6.46, -10.94), (-6.24, -11.06), (-12.70, -0.13), (-6.46, 10.94)]

base = s3d.extrude("Base", s3d.poly(OUTLINE), BASE_DEPTH)
letters = s3d.at(s3d.extrude("Lettering", s3d.text("Kn", LETTER_SIZE), LETTER_HEIGHT), z=BASE_DEPTH)
s3d.join(base, letters)