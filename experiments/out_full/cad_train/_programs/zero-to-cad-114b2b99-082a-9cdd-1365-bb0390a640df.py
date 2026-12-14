import sand3d as s3d

KNOB_LENGTH = 70.0
KNOB_WIDTH = 45.0
KNOB_HEIGHT = 12.0
WALL_THICKNESS = 0.8
BLIND_HOLE_DIAMETER = 10.0
BLIND_HOLE_DEPTH = 6.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 25.0
SLOT_ANGLE1 = 15.0
SLOT_ANGLE2 = -20.0
SLOT_ANGLE3 = 40.0
CHAMFER_DISTANCE = 0.5
FILLET_RADIUS = 2.0

body = s3d.extrude("knob", s3d.rect(KNOB_LENGTH, KNOB_WIDTH, r=FILLET_RADIUS), KNOB_HEIGHT)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="bottom")
s3d.hole(body, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.Frame((0, 0, KNOB_HEIGHT)))
slot = s3d.box("slot", KNOB_HEIGHT + 1, SLOT_WIDTH, SLOT_LENGTH)
slot = s3d.at(slot, x=KNOB_LENGTH / 2 - (KNOB_HEIGHT + 1) / 2, z=KNOB_HEIGHT / 2, rx=SLOT_ANGLE1)
s3d.cut(body, slot)
slot = s3d.box("slot2", KNOB_HEIGHT + 1, SLOT_WIDTH, SLOT_LENGTH)
slot = s3d.at(slot, x=KNOB_LENGTH / 2 - (KNOB_HEIGHT + 1) / 2, z=KNOB_HEIGHT / 2, rx=SLOT_ANGLE2)
s3d.cut(body, slot)
slot = s3d.box("slot3", KNOB_HEIGHT + 1, SLOT_WIDTH, SLOT_LENGTH)
slot = s3d.at(slot, x=KNOB_LENGTH / 2 - (KNOB_HEIGHT + 1) / 2, z=KNOB_HEIGHT / 2, rx=SLOT_ANGLE3)
s3d.cut(body, slot)