import sand3d as s3d

LEFT_X = -36.1
RIGHT_X = 39.27
TOP_Y = 61.43
BOTTOM_Y = -27.44
DEPTH = 70.358
HOLE_RADIUS = 19.26
FILLET_RADIUS = 5.08

WIDTH = RIGHT_X - LEFT_X
HEIGHT = TOP_Y - BOTTOM_Y
CENTER_X = (LEFT_X + RIGHT_X) / 2
CENTER_Y = (TOP_Y + BOTTOM_Y) / 2
HOLE_DIAMETER = 2 * HOLE_RADIUS
plate = s3d.extrude("Filleted rectangular body", s3d.rect(WIDTH, HEIGHT), DEPTH)
s3d.hole(plate, HOLE_DIAMETER, on=( -CENTER_X, -CENTER_Y))
s3d.fillet(plate, FILLET_RADIUS, edges="bottom")