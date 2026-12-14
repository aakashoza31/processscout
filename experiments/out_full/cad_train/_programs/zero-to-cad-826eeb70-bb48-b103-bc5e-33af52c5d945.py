import sand3d as s3d

OUTER_DIAMETER = 60.0
LENGTH = 30.0
INNER_DIAMETER = 30.0
KEY_WIDTH = 5.0
KEY_DEPTH = 8.0
OUTER_CHAMFER = 2.0
SET_SCREW_DIAMETER = 4.0
SET_SCREW_OFFSET = 10.0
SET_SCREW_DEPTH = 8.0

hub = s3d.extrude("hub", s3d.circle(OUTER_DIAMETER), LENGTH)
s3d.hole(hub, INNER_DIAMETER)
keyway = s3d.at(s3d.box("keyway", KEY_DEPTH, KEY_WIDTH, LENGTH), x=KEY_DEPTH / 2, y=OUTER_DIAMETER / 2 - KEY_DEPTH / 2)
s3d.cut(hub, keyway)
s3d.chamfer(hub, OUTER_CHAMFER, edges="keyway")