import sand3d as s3d

LENGTH = 285.0
WIDTH = 185.0
THICKNESS = 25.0
HOLE_RADIUS = 17.5

plate = s3d.extrude("Plate", s3d.rect(LENGTH, WIDTH), THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS)
