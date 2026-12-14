import sand3d as s3d

KNOB_DIAMETER = 60.0
BODY_HEIGHT = 15.0
SHOULDER_HEIGHT = 8.0
SHOULDER_DIAMETER = 80.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 12.0
SLOT_COUNT = 6
FILLET_RADIUS = 2.5
CHAMFER_DEPTH = 0.8

body = s3d.cylinder("Knob", KNOB_DIAMETER, BODY_HEIGHT)
shoulder = s3d.at(s3d.cylinder("Shoulder", SHOULDER_DIAMETER, SHOULDER_HEIGHT), z=BODY_HEIGHT)
s3d.join(body, shoulder)
slot_tool = s3d.extrude("Radial slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), SHOULDER_HEIGHT + 0.01)
slots = s3d.at(slot_tool, z=BODY_HEIGHT - 0.005, on=s3d.ring(SLOT_COUNT, SHOULDER_DIAMETER / 2 - SLOT_WIDTH / 2))
s3d.cut(body, slots)