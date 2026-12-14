import sand3d as s3d

LEFT_X = -21.31
RIGHT_X = 8.89
TOP_Y = 9.96
BOTTOM_Y = -35.69
CIRCLE_RADIUS = 38.19
EXTRUDE_DEPTH = 25.4
EXTRUDE_OFFSET = 25.4

RECTANGLE_WIDTH = RIGHT_X - LEFT_X
RECTANGLE_HEIGHT = TOP_Y - BOTTOM_Y
RECTANGLE_CENTER_X = (LEFT_X + RIGHT_X) / 2
RECTANGLE_CENTER_Y = (TOP_Y + BOTTOM_Y) / 2
CIRCLE_DIAMETER = 2 * CIRCLE_RADIUS

circular_region = s3d.cylinder("CircularRegion", CIRCLE_DIAMETER, EXTRUDE_DEPTH)
rectangular_region = s3d.at(s3d.box("RectangularRegion", RECTANGLE_WIDTH, RECTANGLE_HEIGHT, EXTRUDE_DEPTH), x=RECTANGLE_CENTER_X, y=RECTANGLE_CENTER_Y)
rectangular_region = s3d.at(rectangular_region, z=EXTRUDE_OFFSET)
circular_region = s3d.at(circular_region, z=EXTRUDE_OFFSET)
s3d.join(circular_region, rectangular_region)