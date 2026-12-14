import sand3d as s3d

HALF_WIDTH = 100
PLATE_DEPTH = 40
HOLE_RADIUS = 8
HOLE_SEGMENTS = 64

plate = s3d.box("Plate", 2 * HALF_WIDTH, 2 * HALF_WIDTH, PLATE_DEPTH)
s3d.hole(plate, 2 * HOLE_RADIUS)
