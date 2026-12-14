import sand3d as s3d

BODY_RADIUS = 2.5
BODY_DEPTH = 41.5036
INSERT_RADIUS = 1.65
FEATURE_DEPTH = 9.9

# Rounded millimetre vertex coordinates for the two added end-profile outlines.
END_PROFILE_E2 = [(-0.60, 0.00), (0.60, 0.00), (1.52, -0.77), (1.73, -1.96), (1.13, -3.00), (0.00, -3.41), (-1.13, -3.00), (-1.73, -1.96), (-1.52, -0.77)]
END_PROFILE_E3 = [(-1.20, 1.65), (1.20, 1.65), (1.94, -0.63), (0.00, -2.04), (-1.94, -0.63)]

body = s3d.cylinder("MainBody", 2 * BODY_RADIUS, BODY_DEPTH)
feature_e2 = s3d.extrude("ProfileE2", s3d.poly(END_PROFILE_E2), FEATURE_DEPTH)
feature_e3 = s3d.extrude("ProfileE3", s3d.poly(END_PROFILE_E3), FEATURE_DEPTH)
y_min = min(-BODY_RADIUS, *(point[1] for point in END_PROFILE_E2), *(point[1] for point in END_PROFILE_E3))
y_max = max(BODY_RADIUS, *(point[1] for point in END_PROFILE_E2), *(point[1] for point in END_PROFILE_E3))
y_shift = -(y_min + y_max) / 2
body = s3d.transform(body, y=y_shift)
feature_e2 = s3d.transform(feature_e2, y=y_shift)
feature_e3 = s3d.transform(feature_e3, y=y_shift)
body = s3d.join(body, feature_e2, feature_e3)