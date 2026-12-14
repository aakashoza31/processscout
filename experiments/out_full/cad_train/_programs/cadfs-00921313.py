import sand3d as s3d

HALF_WIDTH = 228.6
HOLE_RADIUS = 190.5
OFFSET_DISTANCE = 25.4
DEPTH = 101.6
SEGMENTS = 128

plate = s3d.extrude("Plate", s3d.rect(2 * HALF_WIDTH, 2 * HALF_WIDTH), DEPTH)
s3d.hole(plate, 2 * HOLE_RADIUS)
s3d.at(plate, z=OFFSET_DISTANCE)