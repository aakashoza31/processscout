import sand3d as s3d

BASE_WIDTH = 180.0
BASE_HEIGHT = 56.0
BASE_DEPTH = 8.0
LETTER_HEIGHT = 5.0
TEXT_SIZE = 35.0

base = s3d.box("Base", BASE_WIDTH, BASE_HEIGHT, BASE_DEPTH)
text = s3d.extrude("Raised_KOHLI", s3d.text("KOHLI", TEXT_SIZE), LETTER_HEIGHT + 0.01)
text = s3d.at(text, z=BASE_DEPTH - 0.01)
s3d.join(base, text)