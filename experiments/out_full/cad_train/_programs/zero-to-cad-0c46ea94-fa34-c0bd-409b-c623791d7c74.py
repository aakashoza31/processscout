import sand3d as s3d

KNOB_OUTER_RADIUS = 30.0
KNOB_HEIGHT = 20.0
GRIP_SLOT_WIDTH = 10.0
GRIP_SLOT_LENGTH = 25.0
HUB_SIDES = 6
HUB_RADIUS = 12.0
HUB_HEIGHT = 15.0
SET_SCREW_DIAMETER = 3.0
SET_SCREW_HEAD_DIAMETER = 6.0
SET_SCREW_HEAD_DEPTH = 2.0
EDGE_CHAMFER = 1.0

base = s3d.cylinder("Knob", KNOB_OUTER_RADIUS * 2, KNOB_HEIGHT)
slot = s3d.box("grip slot", GRIP_SLOT_LENGTH, GRIP_SLOT_WIDTH, KNOB_HEIGHT + HUB_HEIGHT + 2.0)
base = s3d.cut(base, s3d.at(slot, z=KNOB_HEIGHT / 2 - (KNOB_HEIGHT + HUB_HEIGHT + 2.0) / 2))
hub = s3d.at(s3d.extrude("hex hub", s3d.polygon(HUB_SIDES, HUB_RADIUS * 2), HUB_HEIGHT), z=KNOB_HEIGHT)
base = s3d.join(base, hub)
screw = s3d.cylinder("screw bore tool", SET_SCREW_DIAMETER, KNOB_HEIGHT + HUB_HEIGHT + 2.0)
base = s3d.cut(base, s3d.at(screw, z=(KNOB_HEIGHT + HUB_HEIGHT) / 2 - (KNOB_HEIGHT + HUB_HEIGHT + 2.0) / 2))
head = s3d.cylinder("counterbore tool", SET_SCREW_HEAD_DIAMETER, SET_SCREW_HEAD_DEPTH)
base = s3d.cut(base, s3d.at(head, z=KNOB_HEIGHT))
s3d.chamfer(base, EDGE_CHAMFER, edges="top")