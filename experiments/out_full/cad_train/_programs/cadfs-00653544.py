import sand3d as s3d
OUTER_RADIUS = 4.0
BODY_LENGTH = 13.0
BORE_RADIUS = 2.25
BORE_DEPTH = 25.0
body = s3d.cylinder("Body", 2 * OUTER_RADIUS, BODY_LENGTH)
body = s3d.at(body, rx=90, y=BODY_LENGTH / 2, z=OUTER_RADIUS)
s3d.hole(body, 2 * BORE_RADIUS)
