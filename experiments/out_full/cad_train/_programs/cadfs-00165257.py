import sand3d as s3d

HALF_WIDTH = 20.8
PLATE_WIDTH = 2 * HALF_WIDTH
PLATE_THICKNESS = 9.525
HOLE_RADIUS = 17.63

plate = s3d.extrude("Square plate with circular opening", s3d.rect(PLATE_WIDTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS)