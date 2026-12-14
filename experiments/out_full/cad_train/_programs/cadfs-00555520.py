import sand3d as s3d

HEX_VERTEX_RADIUS = 20.86
HEX_FLAT_RADIUS = 18.07
SHAFT_RADIUS = 11.1
HEAD_THICKNESS = 12.7
SHAFT_LENGTH = 50.8
HEX_SIDES = 6
head = s3d.extrude("hex head", s3d.polygon(HEX_SIDES, 2 * HEX_VERTEX_RADIUS), HEAD_THICKNESS)
shaft = s3d.at(s3d.cylinder("shaft", 2 * SHAFT_RADIUS, SHAFT_LENGTH), z=HEAD_THICKNESS)
s3d.join(head, shaft)