import sand3d as s3d

PLATE_HALF_X = 50
PLATE_HALF_Y = 67
PLATE_THICKNESS = 1
HOLE_X = 44
HOLE_Y = 62
HOLE_RADIUS = 2

plate = s3d.box("Plate", 2 * PLATE_HALF_X, 2 * PLATE_HALF_Y, PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(2, 2, 2 * HOLE_X, 2 * HOLE_Y))