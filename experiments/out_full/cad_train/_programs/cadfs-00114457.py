import sand3d as s3d

SMALL_SIDE = 26.7
LARGE_SIDE = 30.0
BACK_DEPTH = 13.0
MIDDLE_DEPTH = 30.0
FRONT_DEPTH = 13.0
CORNER_CHAMFER = 5.0
BORE_RADIUS = 10.0
BORE_DEPTH = 25.0

body = s3d.extrude("Stepped square body", s3d.rect(SMALL_SIDE, SMALL_SIDE, chamfer=CORNER_CHAMFER), BACK_DEPTH)
mid = s3d.at(s3d.extrude("middle", s3d.rect(LARGE_SIDE, LARGE_SIDE, chamfer=CORNER_CHAMFER), MIDDLE_DEPTH), z=BACK_DEPTH)
front = s3d.at(s3d.extrude("front", s3d.rect(SMALL_SIDE, SMALL_SIDE, chamfer=CORNER_CHAMFER), FRONT_DEPTH), z=BACK_DEPTH + MIDDLE_DEPTH)
s3d.join(body, mid, front)
s3d.hole(body, 2 * BORE_RADIUS, on=body.face("top"), depth=BORE_DEPTH)
