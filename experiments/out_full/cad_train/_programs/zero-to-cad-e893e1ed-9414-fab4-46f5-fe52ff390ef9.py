import sand3d as s3d

OUTER_DIAMETER = 90.0
HUB_DIAMETER = 30.0
BODY_THICKNESS = 12.0
GROOVE_DEPTH = 4.0
GROOVE_WIDTH = 5.0
SET_SCREW_THREAD_DIAMETER = 4.5
KEY_SLOT_WIDTH = 8.0
KEY_SLOT_LENGTH = 42.0
CHAMFER_SIZE = 0.8
RIB_HEIGHT = 2.0
RIB_WIDTH = 6.0
RIB_SPACING = 20.0

pulley = s3d.cylinder("Pulley", OUTER_DIAMETER, BODY_THICKNESS)
slot = s3d.box("Key slot", KEY_SLOT_LENGTH, KEY_SLOT_WIDTH, BODY_THICKNESS)
s3d.join(pulley, slot)
groove_radius = OUTER_DIAMETER / 2 - GROOVE_DEPTH
s3d.pocket(pulley, s3d.circle(groove_radius * 2), depth=GROOVE_WIDTH)
s3d.hole(pulley, SET_SCREW_THREAD_DIAMETER, on=(9.0, 0))
rib = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT)
s3d.join(pulley, s3d.at(rib, y=-4.2, z=0))
s3d.chamfer(pulley, CHAMFER_SIZE)
s3d.fillet(pulley, 0.4)