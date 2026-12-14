import sand3d as s3d

PLATE_HALF_LENGTH = 64.0
PLATE_HALF_WIDTH = 14.0
PLATE_THICKNESS = 1.5
TEXT_STRING = "Heidi"
TEXT_HEIGHT = 14.0

plate = s3d.box("Plate", 2 * PLATE_HALF_LENGTH, 2 * PLATE_HALF_WIDTH, PLATE_THICKNESS)
lettering = s3d.extrude("Lettering", s3d.text(TEXT_STRING, TEXT_HEIGHT), PLATE_THICKNESS / 4)
s3d.scale(lettering, 2.7)
s3d.cut(plate, lettering)