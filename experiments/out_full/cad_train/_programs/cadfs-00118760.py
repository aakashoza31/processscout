import sand3d as s3d

OUTER_RADIUS = 32.5
PLATE_THICKNESS = 10.0
CENTER_HOLE_RADIUS = 5.0
BOLT_HOLE_RADIUS = 6.0
BOLT_CIRCLE_RADIUS = 22.0
BOLT_HOLE_COUNT = 6
CHAMFER_WIDTH = 0.5

plate = s3d.cylinder("Chamfered perforated plate", 2 * OUTER_RADIUS, PLATE_THICKNESS)
s3d.hole(plate, 2 * CENTER_HOLE_RADIUS)
s3d.hole(plate, 2 * BOLT_HOLE_RADIUS, on=s3d.ring(BOLT_HOLE_COUNT, BOLT_CIRCLE_RADIUS))
s3d.chamfer(plate, CHAMFER_WIDTH, edges="top bottom", angle=30)