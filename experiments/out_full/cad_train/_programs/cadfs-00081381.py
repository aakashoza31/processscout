import sand3d as s3d

SHAFT_RADIUS = 3.175
SHAFT_LENGTH = 96.52
HEAD_RADIUS = 5.08
HEAD_DEPTH = 2.54

shaft = s3d.cylinder("shaft", 2 * SHAFT_RADIUS, SHAFT_LENGTH)
head = s3d.at(s3d.cylinder("head", 2 * HEAD_RADIUS, HEAD_DEPTH), z=0)
s3d.join(shaft, head)
s3d.at(shaft, z=0)