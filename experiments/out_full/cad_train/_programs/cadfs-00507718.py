import sand3d as s3d

BASE_RADIUS = 12.7
BASE_OFFSET = 25.4
BASE_DEPTH = 1 / 101.6
POST_RADIUS = 2.38
POST_CENTER_Y = 0.352
POST_OFFSET = 25.4
POST_DEPTH = 25.4
SEGMENT_COUNT = 96

base = s3d.cylinder("UnifiedSolid", 2 * BASE_RADIUS, BASE_DEPTH)
post = s3d.at(s3d.cylinder("Post", 2 * POST_RADIUS, POST_DEPTH), y=POST_CENTER_Y)
s3d.join(base, post)