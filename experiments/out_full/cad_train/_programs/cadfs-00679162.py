import sand3d as s3d

HALF_WIDTH = 12.16
HALF_HEIGHT = 12.4841
BODY_DEPTH = 12.7
TEXT_SIZE = 5.0
TEXT_DEPTH = 2.54

body = s3d.extrude("Pentagonal prism", s3d.poly([(-HALF_WIDTH, HALF_HEIGHT), (HALF_WIDTH, HALF_HEIGHT), (HALF_WIDTH, 0), (0, -HALF_HEIGHT), (-HALF_WIDTH, 0)]), BODY_DEPTH)
s3d.at(body, z=TEXT_DEPTH / 2)
letter = s3d.extrude("Raised S", s3d.text("S", TEXT_SIZE), TEXT_DEPTH)
s3d.at(letter, z=0)