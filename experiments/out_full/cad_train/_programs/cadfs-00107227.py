import sand3d as s3d

PLATE_RADIUS = 25.4
PLATE_DEPTH = 5.842
HOLE_RADIUS = 2.921
BOLT_CIRCLE_RADIUS = 15.875

plate = s3d.cylinder("Plate", 2 * PLATE_RADIUS, PLATE_DEPTH)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(0, 0))
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.ring(3, BOLT_CIRCLE_RADIUS, start=90))