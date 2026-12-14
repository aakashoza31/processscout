import sand3d as s3d

OUTER_DIAMETER = 80.0
PULLEY_WIDTH = 20.0
HUB_DIAMETER = 30.0
SHAFT_DIAMETER = 12.0
GROOVE_DEPTH = 2.0
GROOVE_WIDTH = 4.0
KEY_SLOT_WIDTH = 3.0
KEY_SLOT_DEPTH = 5.0
EDGE_FILLET_RADIUS = 1.0

body = s3d.cylinder("Pulley", OUTER_DIAMETER, PULLEY_WIDTH)
s3d.hole(body, SHAFT_DIAMETER)
groove_radius = OUTER_DIAMETER / 2 - GROOVE_DEPTH
groove_z = (PULLEY_WIDTH - GROOVE_WIDTH) / 2
groove = s3d.at(s3d.cylinder("Groove cutter", groove_radius * 2, GROOVE_WIDTH), z=groove_z)
s3d.cut(body, groove)
slot_x = HUB_DIAMETER / 2 - KEY_SLOT_DEPTH / 2
slot = s3d.at(s3d.box("Key slot cutter", KEY_SLOT_WIDTH, PULLEY_WIDTH, PULLEY_WIDTH + 2), x=slot_x, z=-1)
s3d.cut(body, slot)