import sand3d as s3d

HALF_LENGTH = 581.82
HALF_WIDTH = 38.1
HOLE_OFFSET = 537.37
HOLE_RADIUS = 17.4625
EXTRUSION_DEPTH = 19.05

plate = s3d.extrude("Plate", s3d.rect(2 * HALF_LENGTH, 2 * HALF_WIDTH), EXTRUSION_DEPTH)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, 2 * HOLE_OFFSET))