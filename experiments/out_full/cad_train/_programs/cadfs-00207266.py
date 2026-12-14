import sand3d as s3d

HALF_SIDE = 127.0
SIDE = 2 * HALF_SIDE
HOLE_RADIUS = 12.7
HOLE_DIAMETER = 2 * HOLE_RADIUS
HOLE_OFFSET = 85.725
DEPTH = 22.225

plate = s3d.box("Plate", SIDE, SIDE, DEPTH)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET, start=45))