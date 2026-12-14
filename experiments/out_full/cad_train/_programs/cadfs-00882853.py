import sand3d as s3d
PLATE_WIDTH = 40.0
PLATE_HEIGHT = 25.0
CORNER_RADIUS = 5.0
PLATE_THICKNESS = 3.0
HOLE_DIAMETER = 3.38
LETTER_SIZE = 7.0
LETTER_DEPTH = 0.5
plate = s3d.extrude("RubyPlate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=(0, 6.5))
lettering = s3d.extrude("Ruby lettering", s3d.text("Ruby", LETTER_SIZE), LETTER_DEPTH)
lettering = s3d.at(lettering, x=-7.5, y=-3.5, z=0)
s3d.cut(plate, lettering)