import sand3d as s3d

WIDTH = 101.6
DEPTH = 86.36
HEIGHT = 63.5
CHANNEL_WIDTH = 50.8
CHANNEL_FLOOR = 25.4
SCOOP_RADIUS = 12.7
SCOOP_DEPTH = 38.1

body = s3d.box("body", WIDTH, DEPTH, HEIGHT)
channel = s3d.at(s3d.box("channel cutter", CHANNEL_WIDTH, DEPTH, HEIGHT - CHANNEL_FLOOR), z=CHANNEL_FLOOR)
s3d.cut(body, channel)
scoops = s3d.at(s3d.cylinder("scoop cutter", 2 * SCOOP_RADIUS, SCOOP_DEPTH), x=CHANNEL_WIDTH / 2, y=-19.31, z=HEIGHT, rx=90)
scoop_pair = [scoops, s3d.transform(s3d.copy(scoops), mirror="x")]
s3d.cut(body, scoop_pair)
