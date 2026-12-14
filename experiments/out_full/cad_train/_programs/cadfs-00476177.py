import sand3d as s3d

LENGTH = 70.0
WIDTH = 25.0
THICKNESS = 10.0
CORNER_RADIUS = 6.35
HOLE_OFFSET = 26.0
HOLE_RADIUS = 4.4

plate = s3d.extrude("rounded_plate", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, 2 * HOLE_OFFSET))