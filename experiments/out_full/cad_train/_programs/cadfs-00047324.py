import sand3d as s3d

PLATE_WIDTH = 508.0
PLATE_THICKNESS = 12.7
HOLE_RADIUS = 152.4

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS)