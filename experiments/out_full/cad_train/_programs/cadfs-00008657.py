import sand3d as s3d
STEM_RADIUS = 2.921
STEM_LENGTH = 19.05
HEAD_RADIUS = 9.525
HEAD_THICKNESS = 5.842
stem = s3d.at(s3d.cylinder("stem", STEM_RADIUS * 2, STEM_LENGTH), z=HEAD_RADIUS)
head = s3d.at(s3d.cylinder("head", HEAD_RADIUS * 2, HEAD_THICKNESS), x=-HEAD_THICKNESS / 2, y=0, z=HEAD_RADIUS, ry=90)
s3d.join(head, stem)