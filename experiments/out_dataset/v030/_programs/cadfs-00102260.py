import sand3d as s3d

LEFT_X = -19.5
RIGHT_X = 20.5
UPPER_Y = 20.5
LOWER_Y = -19.5
INNER_X = 0.0
INNER_Y = 0.0
DEPTH = 25.0
SMALL_HOLE_RADIUS = 2.05
LARGE_HOLE_RADIUS = 4.05
FRONT_HOLE_X = 10.5
FRONT_HOLE_Z_1 = 19.45
FRONT_HOLE_Z_2 = 5.32
SIDE_HOLE_Y = -10.5
SIDE_HOLE_Z_1 = 19.5
SIDE_HOLE_Z_2 = 5.5
INNER_HOLE_Y = -10.0
INNER_HOLE_Z = 12.5

body = s3d.extrude("L_bracket", s3d.poly([(LEFT_X, UPPER_Y), (INNER_X, UPPER_Y), (INNER_X, INNER_Y), (RIGHT_X, INNER_Y), (RIGHT_X, LOWER_Y), (LEFT_X, LOWER_Y)]), DEPTH)
s3d.hole(body, SMALL_HOLE_RADIUS * 2, depth=45.0, on=s3d.Frame((FRONT_HOLE_X, LOWER_Y, FRONT_HOLE_Z_1), normal=(0, 1, 0)))
s3d.hole(body, SMALL_HOLE_RADIUS * 2, depth=45.0, on=s3d.Frame((FRONT_HOLE_X, LOWER_Y, FRONT_HOLE_Z_2), normal=(0, 1, 0)))
s3d.hole(body, SMALL_HOLE_RADIUS * 2, depth=25.0, on=s3d.Frame((LEFT_X, SIDE_HOLE_Y, SIDE_HOLE_Z_1), normal=(1, 0, 0)))
s3d.hole(body, SMALL_HOLE_RADIUS * 2, depth=25.0, on=s3d.Frame((LEFT_X, SIDE_HOLE_Y, SIDE_HOLE_Z_2), normal=(1, 0, 0)))
s3d.hole(body, LARGE_HOLE_RADIUS * 2, depth=45.0, on=s3d.Frame((INNER_X, INNER_HOLE_Y, INNER_HOLE_Z), normal=(1, 0, 0)))