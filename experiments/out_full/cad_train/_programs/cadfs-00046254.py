import sand3d as s3d

SHAFT_RADIUS = 1.5875
SHAFT_LENGTH = 19.05
HEAD_RADIUS = 3.175
HEAD_LENGTH = 3.175

shaft = s3d.cylinder("shaft", 2 * SHAFT_RADIUS, SHAFT_LENGTH)
head = s3d.at(s3d.cylinder("head", 2 * HEAD_RADIUS, HEAD_LENGTH), z=SHAFT_LENGTH)
s3d.join(shaft, head)