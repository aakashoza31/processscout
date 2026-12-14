import sand3d as s3d

OVERALL_WIDTH = 76.0
OVERALL_HEIGHT = 50.0
THICKNESS = 19.0
CORNER_RADIUS = 5.0
HOLE_DIAMETER = 13.0

plate = s3d.extrude("rounded_plate", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=[(-22.84, 0.0), (21.95, 0.0)])