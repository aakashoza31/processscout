import sand3d as s3d
RADIUS = 10.541
BODY_DEPTH = 69.85
BODY_OFFSET = 25.4
FEATURE_DEPTH = 0.254
body = s3d.cylinder("ParametricBody", 2 * RADIUS, BODY_DEPTH)
body = s3d.at(body, z=BODY_OFFSET)
feature = s3d.extrude("TopFeature", s3d.poly([(0, 0), (RADIUS, 0), (0, RADIUS)]), FEATURE_DEPTH)
feature = s3d.at(feature, z=BODY_OFFSET + BODY_DEPTH)
body = s3d.join(body, feature)