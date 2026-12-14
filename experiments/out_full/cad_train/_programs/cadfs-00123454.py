import sand3d as s3d

HALF_LENGTH = 50.8
HALF_WIDTH = 9.525
HOLE_OFFSET = 38.1
HOLE_RADIUS = 6.35
THICKNESS = 6.35

plate = s3d.extrude("Plate", s3d.rect(2 * HALF_LENGTH, 2 * HALF_WIDTH), THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, 2 * HOLE_OFFSET))