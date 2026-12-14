import sand3d as s3d

LENGTH = 106.0
WIDTH = 8.0
HEIGHT = 10.0
HOLE_RADIUS = 1.0
CHANNEL_LENGTH = 96.0
CHANNEL_BOTTOM = 2.0
CHANNEL_TOP = 8.0
CHANNEL_DEPTH = 25.0

body = s3d.box("Body", LENGTH, WIDTH, HEIGHT)
s3d.hole(body, 2 * HOLE_RADIUS, on=[(-37.5, 0), (-27.5, 0), (0.0, 0), (27.5, 0), (37.5, 0)])
channel = s3d.at(s3d.box("Channel cutter", CHANNEL_LENGTH, CHANNEL_DEPTH, CHANNEL_TOP - CHANNEL_BOTTOM), y=-WIDTH / 2 + CHANNEL_DEPTH / 2, z=CHANNEL_BOTTOM)
s3d.cut(body, channel)