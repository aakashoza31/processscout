import sand3d as s3d
OUTER_RADIUS = 6.35
OVERALL_DEPTH = 25.4
FIRST_BORE_RADIUS = 3.8735
FIRST_BORE_DEPTH = 1.27
SECOND_BORE_RADIUS = 3.18
SECOND_BORE_DEPTH = 6.35
body = s3d.cylinder("SteppedBlindBore", OUTER_RADIUS * 2, OVERALL_DEPTH)
s3d.pocket(body, s3d.circle(FIRST_BORE_RADIUS * 2), depth=FIRST_BORE_DEPTH, on=body.face("top"))
s3d.pocket(body, s3d.circle(SECOND_BORE_RADIUS * 2), depth=SECOND_BORE_DEPTH, on=body.face("top").offset(-FIRST_BORE_DEPTH))