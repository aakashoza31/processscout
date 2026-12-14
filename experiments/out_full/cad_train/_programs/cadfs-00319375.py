import sand3d as s3d

HEAD_DIAMETER = 15.0
STEM_DIAMETER = 5.0
HEAD_DEPTH = 5.0
STEM_DEPTH = 25.0

head = s3d.cylinder("head", HEAD_DIAMETER, HEAD_DEPTH)
stem = s3d.at(s3d.cylinder("stem", STEM_DIAMETER, STEM_DEPTH), z=HEAD_DEPTH)
s3d.join(head, stem)
