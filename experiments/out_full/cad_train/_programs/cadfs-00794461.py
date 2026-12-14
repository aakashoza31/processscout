import sand3d as s3d

PLATE_WIDTH = 140.0
PLATE_LENGTH = 210.0
PLATE_THICKNESS = 16.0
GROOVE_DEPTH = 3.0
GROOVE_HEIGHT = 12.0
LETTER_HEIGHT = 5.08
LETTER_SIZE = 18.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
s3d.cut(plate,
    s3d.at(s3d.box("Long-side groove", GROOVE_DEPTH + 0.02, PLATE_LENGTH, GROOVE_HEIGHT), x=-(PLATE_WIDTH / 2 - GROOVE_DEPTH / 2), z=2.0),
    s3d.at(s3d.box("Long-side groove", GROOVE_DEPTH + 0.02, PLATE_LENGTH, GROOVE_HEIGHT), x=(PLATE_WIDTH / 2 - GROOVE_DEPTH / 2), z=2.0),
    s3d.at(s3d.box("Short-side groove", PLATE_WIDTH, GROOVE_DEPTH + 0.02, GROOVE_HEIGHT), y=-(PLATE_LENGTH / 2 - GROOVE_DEPTH / 2), z=2.0),
    s3d.at(s3d.box("Short-side groove", PLATE_WIDTH, GROOVE_DEPTH + 0.02, GROOVE_HEIGHT), y=(PLATE_LENGTH / 2 - GROOVE_DEPTH / 2), z=2.0))
lettering = s3d.extrude("E.R.", s3d.text("E.R.", LETTER_SIZE), LETTER_HEIGHT)
s3d.at(lettering, z=PLATE_THICKNESS - 0.01)
s3d.join(plate, lettering)