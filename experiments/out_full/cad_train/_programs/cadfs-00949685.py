import sand3d as s3d

LENGTH_HALF = 50.0
CORNER_RADIUS = 5.0
PROFILE_HEIGHT = 16.93
BODY_DEPTH = 25.0
MAIN_HOLE_RADIUS = 5.0
MAIN_HOLE_X = -32.99
MAIN_HOLE_Y = 7.54
CROSS_HOLE_RADIUS = 2.16
CROSS_HOLE_Y = 8.47
BEVEL_WIDTH = 2.0

body = s3d.extrude("Body", s3d.rect(2 * LENGTH_HALF, PROFILE_HEIGHT, r=CORNER_RADIUS), BODY_DEPTH)
s3d.hole(body, 2 * MAIN_HOLE_RADIUS, on=(MAIN_HOLE_X, MAIN_HOLE_Y - PROFILE_HEIGHT / 2))
cross_hole = s3d.at(s3d.cylinder("CrossHoleTool", 2 * CROSS_HOLE_RADIUS, 2 * LENGTH_HALF + 2), y=CROSS_HOLE_Y - PROFILE_HEIGHT / 2, z=BODY_DEPTH / 2, ry=90)
s3d.cut(body, cross_hole)
s3d.chamfer(body, BEVEL_WIDTH, edges="top", angle=30.0)