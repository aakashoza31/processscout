import sand3d as s3d

BODY_RADIUS = 38.1
BODY_HEIGHT = 76.2
EDGE_ROUND = 25.4
CENTER_BORE_RADIUS = 12.7
CENTER_BORE_DEPTH = 180.848
PATTERN_HOLE_DEPTH = 128.27

body = s3d.cylinder("Body", BODY_RADIUS * 2, BODY_HEIGHT)
s3d.fillet(body, EDGE_ROUND, edges=["top", "bottom"])
s3d.hole(body, CENTER_BORE_RADIUS * 2, depth=CENTER_BORE_DEPTH)
# Irregular bore layout, as measured x, y centres and radii in millimetres.
PATTERN_HOLES_A = [(-23.84, 15.57, 7.05), (-22.10, -10.78, 10.01), (10.78, -24.06, 8.36), (-9.69, -23.84, 5.46), (16.22, 15.35, 8.22)]
PATTERN_HOLES_B = [(22.53, -3.16, 6.92), (25.15, -17.09, 4.71), (-14.26, 27.76, 6.11), (-4.03, 19.05, 5.66), (2.94, 32.55, 4.49)]
PATTERN_HOLES_C = [(-34.50, 4.69, 3.47), (-20.19, 5.14, 1.84), (30.13, 9.17, 4.30), (11.35, 29.30, 3.69), (-2.07, -31.99, 4.93)]
for x, y, radius in PATTERN_HOLES_A + PATTERN_HOLES_B + PATTERN_HOLES_C:
    s3d.hole(body, radius * 2, depth=PATTERN_HOLE_DEPTH, on=(x, y, BODY_HEIGHT))