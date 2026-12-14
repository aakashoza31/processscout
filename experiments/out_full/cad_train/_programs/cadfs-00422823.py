import sand3d as s3d

OUTER_RADIUS = 7.62
BODY_DEPTH = 6.35
TOP_RECESS_RADIUS = 5.1181
TOP_RECESS_DEPTH = 1.27
BOTTOM_BORE_RADIUS = 3.1115
BOTTOM_BORE_DEPTH = 3.048

body = s3d.cylinder("Stepped cylindrical body", 2 * OUTER_RADIUS, BODY_DEPTH)
s3d.pocket(body, s3d.circle(2 * TOP_RECESS_RADIUS), depth=TOP_RECESS_DEPTH, on=body.face("top"))
s3d.pocket(body, s3d.circle(2 * BOTTOM_BORE_RADIUS), depth=BOTTOM_BORE_DEPTH, on=body.face("bottom"))