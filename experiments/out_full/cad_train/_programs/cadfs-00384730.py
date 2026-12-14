import sand3d as s3d

LEFT_X = -75.67
RIGHT_X = 76.73
BOTTOM_Y = -42.01
TOP_Y = 46.89
CENTER_Y = 2.44
OUTER_RADIUS = 38.1
HOLE_RADIUS = 25.4
DEPTH = 25.4

WIDTH = RIGHT_X - LEFT_X
HEIGHT = TOP_Y - BOTTOM_Y
CENTER_X = (LEFT_X + RIGHT_X) / 2
RECTANGLE_CENTER_Y = (BOTTOM_Y + TOP_Y) / 2
HALF_DEPTH = DEPTH / 2

plate = s3d.extrude("plate", s3d.rect(WIDTH, HEIGHT), DEPTH)
plate = s3d.at(plate, x=CENTER_X, y=RECTANGLE_CENTER_Y, z=0)
end_caps = s3d.at(s3d.cylinder("end", OUTER_RADIUS * 2, DEPTH), on=[s3d.Frame((LEFT_X, CENTER_Y, 0)), s3d.Frame((RIGHT_X, CENTER_Y, 0))])
s3d.join(plate, end_caps)
s3d.hole(plate, HOLE_RADIUS * 2, on=[s3d.Frame((LEFT_X, CENTER_Y, 0)), s3d.Frame((RIGHT_X, CENTER_Y, 0))])