import sand3d as s3d

TOP_Y = 6.35
BOTTOM_Y = -6.35
RIGHT_TOP_X = 5.71
RIGHT_BOTTOM_X = 8.89
LEFT_X = -7.61
HOLE_RADIUS = 3.3
EXTRUDE_DEPTH = 10.414

profile = s3d.poly([
    (0.0, TOP_Y),
    (RIGHT_TOP_X, TOP_Y),
    (RIGHT_BOTTOM_X, BOTTOM_Y),
    (0.0, BOTTOM_Y),
    (LEFT_X, BOTTOM_Y),
    (LEFT_X, TOP_Y),
])
prism = s3d.extrude("OuterPrism", profile, EXTRUDE_DEPTH)
s3d.hole(prism, 2 * HOLE_RADIUS)
s3d.at(prism, x=-(RIGHT_BOTTOM_X + LEFT_X) / 2, y=-(TOP_Y + BOTTOM_Y) / 2)
