import sand3d as s3d

OUTER_RADIUS = 10.795
NOTCH_RADIUS = 1.36
NOTCH_COUNT = 10
HEIGHT = 10.0
BORE_RADIUS = 3.0
SOCKET_DEPTH = 5.0
SOCKET_CIRCUMRADIUS = 5.72
SOCKET_SIDES = 6
SEGMENTS = 128

part = s3d.cylinder("Scalloped knob", 2 * OUTER_RADIUS, HEIGHT)
s3d.hole(part, 2 * NOTCH_RADIUS, on=s3d.ring(NOTCH_COUNT, OUTER_RADIUS, start=90))
s3d.hole(part, 2 * BORE_RADIUS)
s3d.pocket(part, s3d.polygon(SOCKET_SIDES, 2 * SOCKET_CIRCUMRADIUS), depth=SOCKET_DEPTH, on=part.face("top"))