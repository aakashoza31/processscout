import sand3d as s3d
OUTER_RADIUS = 47.9
INNER_SKETCH_RADIUS = 44.04
DEPTH = 25.4
HOLE_FILLET_RADIUS = 5.08
# Explicitly placed sketch openings: each tuple is the hole centre (x, y) and radius, in mm.
HOLES = [(-20.28, -15.49, 14.35), (-22.68, 18.80, 12.47), (6.27, 32.82, 10.88), (13.09, -18.99, 14.74), (23.60, 13.83, 13.15)]
body = s3d.cylinder("Part", 2 * OUTER_RADIUS, DEPTH)
for x, y, radius in HOLES:
    s3d.hole(body, 2 * radius, on=(x, y))