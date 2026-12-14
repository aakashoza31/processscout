import sand3d as s3d

WIDTH = 25.0
LEG = 17.0
THICKNESS = 8.0
DEPTH = 17.0
HOLE_DIAMETER = 1.0
HOLE_SPACING_Y = 12.38
HOLE_FIRST_Y = -2.06

body = s3d.extrude("Bracket", s3d.poly([(-WIDTH/2, -12.5), (WIDTH/2, -12.5), (WIDTH/2, 12.5), (WIDTH/2 - THICKNESS, 12.5), (WIDTH/2 - THICKNESS, -4.5), (-WIDTH/2, -4.5)]), DEPTH)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(1, 2, 0, HOLE_SPACING_Y).move(y=HOLE_FIRST_Y + HOLE_SPACING_Y/2, z=DEPTH/2).turn(ry=90))