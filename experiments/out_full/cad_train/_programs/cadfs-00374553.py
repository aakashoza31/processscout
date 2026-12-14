import sand3d as s3d

SHAFT_RADIUS = 2.175
SHAFT_LENGTH = 8.3
HEAD_DEPTH = 4.0
HEAD_DIAMETER = 17.35
shaft = s3d.cylinder("Part", SHAFT_RADIUS * 2, SHAFT_LENGTH)
head = s3d.at(s3d.extrude("Head", s3d.polygon(8, HEAD_DIAMETER), HEAD_DEPTH), z=SHAFT_LENGTH)
s3d.join(shaft, head)