import sand3d as s3d

X_MIN = -186.01
X_MAX = 169.59
Y_MIN = -76.2
Y_MAX = 76.2
THICKNESS = 6.35
CORNER_RADIUS = 5.08
SMALL_DIAMETER = 2.54
LARGE_DIAMETER = 7.62

plate = s3d.extrude("Plate", s3d.rect(X_MAX - X_MIN, Y_MAX - Y_MIN, r=CORNER_RADIUS), THICKNESS)
# Four small-hole centres around the central large hole, in plate-centred millimetres.
CENTRAL_SMALL_HOLE_CENTRES = [(-7.62, 0), (0, 7.62), (7.62, 0), (0, -7.62)]
s3d.hole(plate, SMALL_DIAMETER, on=CENTRAL_SMALL_HOLE_CENTRES)
# Eight small-hole centres around the lower-right large hole, in plate-centred mm, rounded to 0.01.
CLUSTER_SMALL_HOLE_CENTRES = [(119.78, -48.96), (127.40, -56.58), (112.16, -56.58), (119.78, -64.20), (114.53, -51.05), (125.25, -51.28), (125.44, -61.67), (114.55, -62.12)]
s3d.hole(plate, SMALL_DIAMETER, on=CLUSTER_SMALL_HOLE_CENTRES)
# Eight large-hole centres in plate-centred millimetres, rounded to 0.01.
LARGE_HOLE_CENTRES = [(0, 0), (119.78, -56.58), (146.90, 61.26), (-148.40, -54.90), (81.74, 58.80), (-151.92, 61.16), (-82.84, 59.28), (0, 56.72)]
s3d.hole(plate, LARGE_DIAMETER, on=LARGE_HOLE_CENTRES)