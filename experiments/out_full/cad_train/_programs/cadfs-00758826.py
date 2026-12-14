import sand3d as s3d
PLATE_LENGTH = 63.5
PLATE_WIDTH = 38.1
PLATE_THICKNESS = 6.35
PLATE_BOTTOM = 25.4
CORNER_RADIUS = 5.08
HOLE_CENTER_X = 11.06
HOLE_CENTER_Y = 30.52
HOLE_RADIUS = 4.64
LETTER_HEIGHT = 3.175
LETTER_SIZE = 7.0
plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.fillet(plate, CORNER_RADIUS, edges="all")
s3d.hole(plate, 2 * HOLE_RADIUS, on=(HOLE_CENTER_X - PLATE_LENGTH / 2, HOLE_CENTER_Y - PLATE_WIDTH / 2), depth=PLATE_THICKNESS)
lettering = s3d.extrude("Raised lettering", s3d.text("Holly Prochaska", LETTER_SIZE), LETTER_HEIGHT)
lettering = s3d.at(lettering, z=PLATE_THICKNESS)
s3d.join(plate, lettering)