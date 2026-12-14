import sand3d as s3d
OUTER_RADIUS = 12.5
BODY_DEPTH = 10.0
BORE_RADIUS = 10.0
BORE_DEPTH = 3.0
body = s3d.cylinder("ParametricCylinder", 2 * OUTER_RADIUS, BODY_DEPTH)
s3d.hole(body, 2 * BORE_RADIUS, depth=BORE_DEPTH, on=body.face("top"))