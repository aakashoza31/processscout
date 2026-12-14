import sand3d as s3d

OUTER_RADIUS = 3.5
HOLE_RADIUS = 0.75
LEFT_HOLE_X = -1.58
RIGHT_HOLE_X = 2.03
HOLE_Y = 0.0
THICKNESS = 1.0

plate = s3d.cylinder("ParametricPart", 2 * OUTER_RADIUS, THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(LEFT_HOLE_X, HOLE_Y), (RIGHT_HOLE_X, HOLE_Y)])