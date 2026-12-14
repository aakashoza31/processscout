import sand3d as s3d

CENTER_A = (-45.64, 49.49)
CENTER_B = (-9.41, 12.98)
OUTER_RADIUS_A = 22.22
INNER_RADIUS_A = 11.71
OUTER_RADIUS_B = 23.98
INNER_RADIUS_B = 12.51
DEPTH = 87.884
# Bridge perimeter tangent corners from the source sketch, rounded to 0.01 mm.
BRIDGE_POINTS = [(-63.21, 35.89), (-24.70, -5.49), (6.95, 30.50), (-28.46, 63.58)]

X_SHIFT = -(CENTER_A[0] - OUTER_RADIUS_A + CENTER_B[0] + OUTER_RADIUS_B) / 2
Y_SHIFT = -(CENTER_B[1] - OUTER_RADIUS_B + CENTER_A[1] + OUTER_RADIUS_A) / 2
outer_a = s3d.at(s3d.cylinder("Outer A", OUTER_RADIUS_A * 2, DEPTH), x=CENTER_A[0] + X_SHIFT, y=CENTER_A[1] + Y_SHIFT)
outer_b = s3d.at(s3d.cylinder("Outer B", OUTER_RADIUS_B * 2, DEPTH), x=CENTER_B[0] + X_SHIFT, y=CENTER_B[1] + Y_SHIFT)
bridge = s3d.extrude("Bridge", s3d.poly([(BRIDGE_POINTS[0][0] + X_SHIFT, BRIDGE_POINTS[0][1] + Y_SHIFT), (BRIDGE_POINTS[1][0] + X_SHIFT, BRIDGE_POINTS[1][1] + Y_SHIFT), (BRIDGE_POINTS[2][0] + X_SHIFT, BRIDGE_POINTS[2][1] + Y_SHIFT), (BRIDGE_POINTS[3][0] + X_SHIFT, BRIDGE_POINTS[3][1] + Y_SHIFT)]), DEPTH)
part = s3d.join(outer_a, outer_b, bridge)
s3d.hole(part, INNER_RADIUS_A * 2, on=s3d.Frame((CENTER_A[0] + X_SHIFT, CENTER_A[1] + Y_SHIFT, 0)))
s3d.hole(part, INNER_RADIUS_B * 2, on=s3d.Frame((CENTER_B[0] + X_SHIFT, CENTER_B[1] + Y_SHIFT, 0)))