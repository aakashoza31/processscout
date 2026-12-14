import sand3d as s3d

PLATE_RADIUS = 59.79
PLATE_BOTTOM = 25.0
PLATE_THICKNESS = 10.0
HOLE_Y = 41.89
HOLE_RADIUS = 5.89
HOLE_MARGIN = 5.0
LETTER_HEIGHT = 5.0
LETTER_OVERLAP = 0.2
LETTER_SIZE = 10.0
TEXT_GAP = 3.0

plate = s3d.cylinder("plate", 2 * PLATE_RADIUS, PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(0, HOLE_Y))
ava = s3d.extrude("ava", s3d.text("ava", LETTER_SIZE), LETTER_HEIGHT)
ava = s3d.at(ava, y=TEXT_GAP / 2, z=PLATE_THICKNESS - LETTER_OVERLAP)
year = s3d.extrude("2017", s3d.text("2017", LETTER_SIZE), LETTER_HEIGHT)
year = s3d.at(year, y=-TEXT_GAP / 2, z=PLATE_THICKNESS - LETTER_OVERLAP)
s3d.join(plate, ava, year)