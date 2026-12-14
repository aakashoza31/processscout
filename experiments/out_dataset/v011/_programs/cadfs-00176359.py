import sand3d as s3d

MAIN_LENGTH = 52.5
BORE_DEPTH_FRONT = 9
BORE_DEPTH_REAR = 11
OUTER_RADIUS = 4.5
BORE_RADIUS = 4

part = s3d.cylinder("part", OUTER_RADIUS * 2, MAIN_LENGTH)
s3d.hole(part, BORE_RADIUS * 2, depth=BORE_DEPTH_FRONT, on=part.face("bottom"))
s3d.hole(part, BORE_RADIUS * 2, depth=BORE_DEPTH_REAR, on=part.face("top"))
