import sand3d as s3d

OUTER_RADIUS = 38.1
BORE_RADIUS = 25.4
BOLT_RADIUS = 3.175
BODY_DEPTH = 50.8
BORE_DEPTH = 48.26

# The three bolt-hole centres are measured, nonuniform coordinates, rounded to 0.01 mm.
BOLT_CENTERS = [(3.53, 31.55), (-29.09, -12.72), (25.56, -18.83)]

body = s3d.cylinder("Body", OUTER_RADIUS * 2, BODY_DEPTH)
s3d.hole(body, BORE_RADIUS * 2, depth=BORE_DEPTH, on=(0, 0, BODY_DEPTH))
s3d.hole(body, BOLT_RADIUS * 2, on=BOLT_CENTERS)