import sand3d as s3d

STEM_RADIUS = 2.0
HEAD_RADIUS = 5.0
STEM_DEPTH = 10.0
HEAD_DEPTH = 7.5

stem = s3d.cylinder("stem", STEM_RADIUS * 2, STEM_DEPTH)
head = s3d.at(s3d.cylinder("head", HEAD_RADIUS * 2, HEAD_DEPTH), z=STEM_DEPTH)
piece = s3d.join(stem, head)
