import sand3d as s3d

SMALL_RADIUS = 19.0
LARGE_RADIUS = 25.0
FIRST_DEPTH = 151.0
SECOND_DEPTH = 96.5
FILLET_RADIUS = 2.0
OFFSET_X = -0.0223
OFFSET_Y = 0.0553

small_body = s3d.at(s3d.cylinder("Small extrusion", SMALL_RADIUS * 2, FIRST_DEPTH), z=SECOND_DEPTH)
large_body = s3d.at(s3d.cylinder("Large extrusion", LARGE_RADIUS * 2, SECOND_DEPTH), x=OFFSET_X, y=OFFSET_Y)
body = s3d.join(small_body, large_body)
s3d.soften(body, FILLET_RADIUS, angle=20)