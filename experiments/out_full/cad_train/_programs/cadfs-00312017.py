import sand3d as s3d

PLATE_LENGTH = 90.0
PLATE_WIDTH = 30.0
PLATE_THICKNESS = 3.0
CORNER_RADIUS = 5.0
EDGE_RADIUS = 1.0
HOLE_X = -36.0
HOLE_Y = 6.0
HOLE_RADIUS = 5.0
TEXT_SIZE = 16.0
TEXT_DEPTH = 1.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.fillet(plate, EDGE_RADIUS, edges="top bottom")
s3d.hole(plate, HOLE_RADIUS * 2, on=(HOLE_X, HOLE_Y))
lettering = s3d.extrude("PLA lettering", s3d.text("PLA", TEXT_SIZE), TEXT_DEPTH)
s3d.at(lettering, x=0, y=0, z=PLATE_THICKNESS - TEXT_DEPTH)
s3d.cut(plate, lettering)