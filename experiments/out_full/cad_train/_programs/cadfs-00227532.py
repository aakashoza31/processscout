import sand3d as s3d

HEAD_RADIUS = 12.7
HEAD_LENGTH = 25.4
EDGE_ROUND_RADIUS = 5.08
STEM_RADIUS = 6.35
STEM_LENGTH = 15.24

head = s3d.cylinder("Head", HEAD_RADIUS * 2, HEAD_LENGTH)
s3d.fillet(head, EDGE_ROUND_RADIUS, edges=["top", "bottom"])
stem = s3d.at(s3d.cylinder("Stem", STEM_RADIUS * 2, STEM_LENGTH), z=HEAD_LENGTH)
s3d.join(head, stem)