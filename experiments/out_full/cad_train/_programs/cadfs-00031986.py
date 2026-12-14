import sand3d as s3d

LEFT_X = -41.35
RIGHT_X = 42.43
BOTTOM_Y = 7.03
TOP_Y = 32.43
CORNER_RADIUS = 6.35
THICKNESS = 3.81
HOLE_X = 33.53
HOLE_Y = 19.73
HOLE_RADIUS = 6.35
TEXT_HEIGHT = 15.0
TEXT_DEPTH = 1.8

WIDTH = RIGHT_X - LEFT_X
HEIGHT = TOP_Y - BOTTOM_Y
CENTER_X = (LEFT_X + RIGHT_X) / 2
CENTER_Y = (BOTTOM_Y + TOP_Y) / 2

plate = s3d.extrude("Nikki_Plate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=(HOLE_X - CENTER_X, HOLE_Y - CENTER_Y))
lettering = s3d.extrude("Nikki lettering", s3d.text("Nikki", TEXT_HEIGHT), TEXT_DEPTH)
lettering = s3d.at(lettering, x=-1.5, z=THICKNESS - TEXT_DEPTH)
s3d.cut(plate, lettering)