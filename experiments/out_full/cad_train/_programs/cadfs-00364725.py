import sand3d as s3d

OUTER_RADIUS = 25.4
CENTER_HOLE_RADIUS = 8.0
BOLT_HOLE_RADIUS = 3.2385
BOLT_CIRCLE_RADIUS = 16.6624
PLATE_THICKNESS = 4.7625

plate = s3d.extrude("Flange", s3d.circle(2 * OUTER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, 2 * CENTER_HOLE_RADIUS)
s3d.hole(plate, 2 * BOLT_HOLE_RADIUS, on=s3d.ring(3, BOLT_CIRCLE_RADIUS, start=90, angle=-360))