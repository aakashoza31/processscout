import sand3d as s3d

PART_WIDTH = 12.0
PART_LENGTH = 15.0
CORNER_RADIUS = 4.0
THICKNESS = 4.0
HOLE_RADIUS = 1.625

plate = s3d.extrude("rounded_plate", s3d.rect(PART_WIDTH, PART_LENGTH, r=CORNER_RADIUS), THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS)
