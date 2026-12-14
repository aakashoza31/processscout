import sand3d as s3d

HALF_WIDTH = 8.0
HALF_LENGTH = 13.0
PLATE_THICKNESS = 1.27
HOLE_RADIUS = 1.5
HOLE_X = -5.4
HOLE_Y = 10.15
HOLE_SPACING = 2.0 * HOLE_Y

plate = s3d.extrude("Plate", s3d.rect(2.0 * HALF_WIDTH, 2.0 * HALF_LENGTH), PLATE_THICKNESS)
s3d.hole(plate, 2.0 * HOLE_RADIUS, on=[(-5.4, 10.15), (-5.4, -10.15)])