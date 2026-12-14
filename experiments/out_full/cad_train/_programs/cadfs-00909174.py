import sand3d as s3d

OUTER_RADIUS = 50.8
INNER_RADIUS = 25.4
BOLT_CIRCLE_RADIUS = 33.02
BOLT_HOLE_RADIUS = 5.08
THICKNESS = 25.4

flange = s3d.cylinder("Flange", 2 * OUTER_RADIUS, THICKNESS)
s3d.hole(flange, 2 * INNER_RADIUS)
s3d.hole(flange, 2 * BOLT_HOLE_RADIUS, on=s3d.ring(4, BOLT_CIRCLE_RADIUS))