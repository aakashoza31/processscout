import sand3d as s3d

PLATE_LENGTH = 228.6
PLATE_WIDTH = 76.2
PLATE_THICKNESS = 12.954
ENGRAVING_DEPTH = 5.08
TEXT_HEIGHT = 45.0

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
mark = s3d.extrude("Mark", s3d.text("Mark", TEXT_HEIGHT), ENGRAVING_DEPTH + 0.2)
mark = s3d.at(mark, z=PLATE_THICKNESS - ENGRAVING_DEPTH)
s3d.cut(plate, mark)