import sand3d as s3d

LEFT_X = -150.04
RIGHT_X = 49.96
BOTTOM_Y = -6.11
TOP_Y = 193.89
HOLE_RADIUS = 37.5
PLATE_THICKNESS = 25
PLATE_WIDTH = RIGHT_X - LEFT_X
PLATE_HEIGHT = TOP_Y - BOTTOM_Y

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
# Through-hole centres relative to the centred plate sketch, in millimetres.
HOLE_CENTRES = [(-56.83, 10.58), (29.6, 24.86)]
s3d.hole(plate, 2 * HOLE_RADIUS, on=HOLE_CENTRES)