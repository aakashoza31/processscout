import sand3d as s3d

BOLT_LENGTH = 152.4
SHAFT_RADIUS = 3.97
HEAD_RADIUS = 6.35
HEAD_DEPTH = 7 / 812.8
START_OFFSET = 25.4
CHAMFER_WIDTH = 0.635

shaft = s3d.cylinder("Bolt", SHAFT_RADIUS * 2, BOLT_LENGTH - CHAMFER_WIDTH)
shaft = s3d.at(shaft, z=START_OFFSET)
tip = s3d.cone("tip", SHAFT_RADIUS * 2, CHAMFER_WIDTH, d2=(SHAFT_RADIUS - CHAMFER_WIDTH) * 2)
tip = s3d.at(tip, z=START_OFFSET + BOLT_LENGTH - CHAMFER_WIDTH)
head = s3d.extrude("head", s3d.polygon(6, HEAD_RADIUS * 2), HEAD_DEPTH)
head = s3d.at(head, rz=-30, z=START_OFFSET)
s3d.join(shaft, tip, head)