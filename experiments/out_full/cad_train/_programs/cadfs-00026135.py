import sand3d as s3d

PLATE_HALF_LENGTH = 185
PLATE_HALF_WIDTH = 50
PLATE_DEPTH = 10
HOLE_OFFSET = 78.5
HOLE_RADIUS = 5.05

plate = s3d.extrude("Plate", s3d.rect(2 * PLATE_HALF_LENGTH, 2 * PLATE_HALF_WIDTH), PLATE_DEPTH)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, 2 * HOLE_OFFSET))