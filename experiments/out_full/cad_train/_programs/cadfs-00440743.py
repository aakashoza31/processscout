import sand3d as s3d

PLATE_WIDTH = 70.0
PLATE_HEIGHT = 60.0
PLATE_DEPTH = 1.2
TEXT_HEIGHT = 18.0
TEXT_DEPTH = 2.0
TEXT_OVERLAP = 0.1

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
letters = s3d.extrude("BED", s3d.text("BED", TEXT_HEIGHT), TEXT_DEPTH)
letters = s3d.at(letters, z=PLATE_DEPTH - TEXT_OVERLAP)
s3d.join(plate, letters)