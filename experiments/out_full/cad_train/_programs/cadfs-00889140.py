import sand3d as s3d

HALF_WIDTH = 18.25
PLATE_THICKNESS = 2.0
CORNER_RADIUS = 7.5
BASE_HEIGHT = 0.0
LETTER_HEIGHT = 1.035
TEXT_SIZE = 5.0

plate = s3d.extrude("Plate", s3d.rect(2 * HALF_WIDTH, 2 * HALF_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
lettering = s3d.at(s3d.extrude("Raised lettering", s3d.text("Get\nSchwifty", TEXT_SIZE), LETTER_HEIGHT), z=BASE_HEIGHT + PLATE_THICKNESS)
s3d.join(plate, lettering)