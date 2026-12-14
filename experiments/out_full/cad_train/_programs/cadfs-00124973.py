import sand3d as s3d

STEM_RADIUS = 4.7625
HEAD_RADIUS = 14.2875
STEM_FORWARD = 80.8482
STEM_BACKWARD = 12.7
HEAD_DEPTH = 9.525

STEM_HEIGHT = STEM_FORWARD + STEM_BACKWARD

stem = s3d.at(s3d.cylinder("stem", STEM_RADIUS * 2, STEM_HEIGHT), x=-4.7625, z=0)
head = s3d.at(s3d.cylinder("head", HEAD_RADIUS * 2, HEAD_DEPTH), z=STEM_HEIGHT)
s3d.join(stem, head)