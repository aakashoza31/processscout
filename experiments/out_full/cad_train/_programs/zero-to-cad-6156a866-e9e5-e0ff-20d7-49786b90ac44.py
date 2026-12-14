import sand3d as s3d

BODY_WIDTH = 80.0
BODY_HEIGHT = 30.0
BODY_THICKNESS = 12.0
SLOT_WIDTH = 6.35
SLOT_LENGTH = BODY_HEIGHT * 0.9
SLOT_SPACING = 20.0
FILLET_RADIUS = 1.78
CLEARANCE_HOLE_DIAMETER = 12.0

part = s3d.box("Clip", BODY_WIDTH, BODY_HEIGHT, BODY_THICKNESS)
s3d.hole(part, CLEARANCE_HOLE_DIAMETER)
slot = s3d.extrude("slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), BODY_THICKNESS)
s3d.cut(part, s3d.at(s3d.copy(slot), x=-SLOT_SPACING / 2))
s3d.cut(part, s3d.at(slot, x=SLOT_SPACING / 2))
s3d.fillet(part, FILLET_RADIUS, edges="side")