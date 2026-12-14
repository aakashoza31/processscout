import sand3d as s3d

CAP_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
BOTTOM_FLANGE_DIAMETER = 90.0
BOTTOM_FLANGE_THICKNESS = 8.0
INNER_RADIUS = CAP_DIAMETER / 2 - WALL_THICKNESS
OUTER_RADIUS = CAP_DIAMETER / 2
GROOVE_DEPTH = 1.5
GROOVE_WIDTH = 3.0
GROOVE_POSITION = CAP_HEIGHT * 0.4
CHAMFER_SIZE = 1.0
VENT_SLOT_WIDTH = 10.0
VENT_SLOT_HEIGHT = 5.0
VENT_Z = CAP_HEIGHT * 0.6
RIB_THICKNESS = 2.0
RIB_HEIGHT = 10.0
RIB_WIDTH = 20.0
KEY_SLOT_WIDTH = 12.0
KEY_SLOT_DEPTH = WALL_THICKNESS + 2.0

body = s3d.cylinder("Cap", CAP_DIAMETER, CAP_HEIGHT)
flange = s3d.cylinder("Bottom flange", BOTTOM_FLANGE_DIAMETER, BOTTOM_FLANGE_THICKNESS)
body = s3d.join(body, flange)
inner = s3d.cylinder("Interior", INNER_RADIUS * 2, CAP_HEIGHT + WALL_THICKNESS + 2.0)
body = s3d.cut(body, inner)
groove = s3d.at(s3d.cylinder("Groove", (INNER_RADIUS + GROOVE_DEPTH) * 2, GROOVE_WIDTH), z=GROOVE_POSITION - GROOVE_WIDTH / 2)
body = s3d.cut(body, groove)
vent = s3d.at(s3d.box("Vent", WALL_THICKNESS + 0.5 + WALL_THICKNESS + 2.0, VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), x=OUTER_RADIUS, z=VENT_Z)
body = s3d.cut(body, vent)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=INNER_RADIUS - RIB_THICKNESS / 2, z=CAP_HEIGHT - RIB_HEIGHT)
body = s3d.join(body, rib)
key_height = CAP_HEIGHT * 0.2
key_x = OUTER_RADIUS - WALL_THICKNESS / 2 - KEY_SLOT_DEPTH / 2
key = s3d.at(s3d.box("Key slot", KEY_SLOT_WIDTH, KEY_SLOT_DEPTH, key_height), x=key_x, z=CAP_HEIGHT * 0.8 + key_height / 2)
body = s3d.cut(body, key)
s3d.chamfer(body, CHAMFER_SIZE, edges="top bottom")