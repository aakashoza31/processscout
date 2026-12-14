import sand3d as s3d

BASE_RADIUS = 8.5
BASE_HEIGHT = 4.0
STEM_RADIUS = 5.0
STEM_HEIGHT = 100.0
UPPER_RADIUS = 4.0
UPPER_HEIGHT = 5.0
HEX_RADIUS = 0.866
HEX_HEIGHT = 5.0
BORE_RADIUS = 0.5
BORE_DEPTH = 116.7

part = s3d.cylinder("base", BASE_RADIUS * 2, BASE_HEIGHT)
stem = s3d.at(s3d.cylinder("stem", STEM_RADIUS * 2, STEM_HEIGHT), z=BASE_HEIGHT)
s3d.join(part, stem)
upper = s3d.at(s3d.cylinder("upper", UPPER_RADIUS * 2, UPPER_HEIGHT), z=STEM_HEIGHT)
s3d.join(part, upper)
hex_post = s3d.at(s3d.extrude("hex post", s3d.polygon(6, HEX_RADIUS * 2), HEX_HEIGHT), z=STEM_HEIGHT + UPPER_HEIGHT)
s3d.join(part, hex_post)
s3d.hole(part, BORE_RADIUS * 2, depth=BORE_DEPTH)