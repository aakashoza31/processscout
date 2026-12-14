import sand3d as s3d

OUTER_RADIUS = 15.0
INNER_RADIUS = OUTER_RADIUS / 2.0
BASE_DEPTH = 2.0
LETTER_HEIGHT = 1.0
LETTER_SIZE = 12.0
OVERLAP = 0.05

base = s3d.tube("AnnularBase", OUTER_RADIUS * 2, INNER_RADIUS * 2, BASE_DEPTH)
letter = s3d.extrude("RaisedD", s3d.text("D", LETTER_SIZE), LETTER_HEIGHT)
letter = s3d.at(letter, z=BASE_DEPTH - OVERLAP)
s3d.join(base, letter)