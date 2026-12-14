import sand3d as s3d
OUTER_RADIUS = 12.7
BORE_RADIUS = 6.35
INNER_RADIUS = 4.0005
BOLT_X = 6.41
BOLT_Y = 8.69
BOLT_RADIUS = 1.3
BODY_DEPTH = 25.4
COLLAR_DEPTH = 7.62
body = s3d.cylinder("Part", OUTER_RADIUS * 2, BODY_DEPTH)
s3d.hole(body, BORE_RADIUS * 2)
s3d.hole(body, BOLT_RADIUS * 2, on=[(-BOLT_X, -BOLT_Y), (-BOLT_X, BOLT_Y), (BOLT_X, -BOLT_Y), (BOLT_X, BOLT_Y)])
collar = s3d.cylinder("Collar", BORE_RADIUS * 2, COLLAR_DEPTH)
s3d.hole(collar, INNER_RADIUS * 2)