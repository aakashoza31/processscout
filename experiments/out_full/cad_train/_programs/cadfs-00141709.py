import sand3d as s3d

HALF_WIDTH = 42.5
CORNER_CENTER = 32.5
CORNER_RADIUS = HALF_WIDTH - CORNER_CENTER
HOLE_RADIUS = 33.5
THICKNESS = 5.0

plate = s3d.extrude("Rounded square plate", s3d.offset(s3d.rect(2 * CORNER_CENTER, 2 * CORNER_CENTER), CORNER_RADIUS), THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS)