import sand3d as s3d

BASE_RADIUS = 5.0
BASE_HEIGHT = 2.5
BODY_RADIUS = 9.0
BODY_HEIGHT = 17.5 - BASE_HEIGHT
BORE_RADIUS = 3.55
BORE_DEPTH = 16.5
FLUTE_RADIUS = 2.0
FLUTE_CENTER_RADIUS = 10.5
FLUTE_COUNT = 16
FLUTE_DEPTH = 14.0
TOP_FILLET_RADIUS = 0.5

part = s3d.cylinder("part", 2 * BASE_RADIUS, BASE_HEIGHT)
upper = s3d.at(s3d.cylinder("upper body", 2 * BODY_RADIUS, BODY_HEIGHT), z=BASE_HEIGHT)
s3d.join(part, upper)
s3d.fillet(part, TOP_FILLET_RADIUS, edges="top")
s3d.hole(part, 2 * BORE_RADIUS, depth=BORE_DEPTH, on=part.face("bottom"))
flutes = s3d.at(s3d.cylinder("flute cutter", 2 * FLUTE_RADIUS, FLUTE_DEPTH), on=s3d.ring(FLUTE_COUNT, FLUTE_CENTER_RADIUS), z=BASE_HEIGHT)
s3d.cut(part, flutes)