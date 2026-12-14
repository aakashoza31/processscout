import sand3d as s3d

OUTER_RADIUS = 100.0
INNER_RADIUS = 60.25
BOLT_RADIUS = 6.0
PLATE_DEPTH = 10.0

# Bolt-hole centres from the source sketch, rounded to 0.01 mm.
BOLT_CENTRES = [(-69.44, -39.72), (69.12, -40.28), (0.32, 80.00)]

plate = s3d.cylinder("Flanged plate", OUTER_RADIUS * 2, PLATE_DEPTH)
s3d.hole(plate, INNER_RADIUS * 2)
s3d.hole(plate, BOLT_RADIUS * 2, on=BOLT_CENTRES)