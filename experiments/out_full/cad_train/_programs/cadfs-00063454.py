import sand3d as s3d

OUTER_RADIUS = 7.14
INNER_RADIUS = 2.38
HEIGHT = 120
HOLE_X = 1.84
HOLE_Y = 1.51

outer = s3d.cylinder("outer", 2 * OUTER_RADIUS, HEIGHT)
bore = s3d.at(s3d.cylinder("bore", 2 * INNER_RADIUS, HEIGHT), x=HOLE_X, y=HOLE_Y)
s3d.cut(outer, bore)