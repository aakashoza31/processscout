import sand3d as s3d

PLATE_LENGTH = 45.0
PLATE_WIDTH = 15.0
PLATE_THICKNESS = 1.0
CORNER_RADIUS = 5.0
HOLE_DIAMETER = 7.0
HOLE_X = -17.5
HOLE_Y = 2.5
TEXT_HEIGHT = 7.0
TEXT_DEPTH = 1.0
TEXT_LIFT = 0.05

plate = s3d.extrude("Finno_tag", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=(HOLE_X, HOLE_Y))
lettering = s3d.extrude("Finno raised lettering", s3d.text("Finno", TEXT_HEIGHT), TEXT_DEPTH)
lettering = s3d.at(lettering, x=0, y=-TEXT_HEIGHT / 2.5, z=PLATE_THICKNESS)
s3d.join(plate, lettering)