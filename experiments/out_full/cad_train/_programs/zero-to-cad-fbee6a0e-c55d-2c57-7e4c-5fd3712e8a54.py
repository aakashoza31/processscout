import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 3.0
CORNER_RADIUS = 5.0
FILLET_RADIUS = 3.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 50.0
SLOT_ANGLE = 45.0
CUTTER_CLEARANCE = PLATE_THICKNESS
CUTTER_DEPTH = PLATE_THICKNESS + 2.0 * CUTTER_CLEARANCE

plate = s3d.extrude("mount_plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=FILLET_RADIUS), PLATE_THICKNESS)
slots = s3d.extrude("slot_cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), CUTTER_DEPTH)
slots = s3d.at(slots, z=-CUTTER_CLEARANCE, rz=SLOT_ANGLE)
other_slot = s3d.transform(s3d.copy(slots), rz=-2.0 * SLOT_ANGLE)
s3d.cut(plate, slots, other_slot)